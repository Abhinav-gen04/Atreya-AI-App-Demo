from __future__ import annotations

import argparse
from typing import Any, Dict

import uvicorn
from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
import cv2, numpy as np, tempfile, time
from scipy import signal

from .predict import Predictor
from .recommend import recommend
from .schema import QuestionnaireBase, RecommendRequest, ScoreResponse, RecommendResponse
from .utils import MODEL_VERSION, POLICY_VERSION, Paths, get_logger, load_config


logger = get_logger()


def process_video(file_path: str) -> float | None:
    """Extract HR from finger+flash video using red channel PPG."""
    cap = cv2.VideoCapture(file_path)
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    vals, times = [], []

    while True:
        ret, frame = cap.read()
        if not ret:
            break
        mean_red = np.mean(frame[:, :, 2])  # red channel
        vals.append(mean_red)
        times.append(time.time())

    cap.release()

    if len(vals) < fps * 5:  # need at least 5 seconds
        return None

    # Band-pass filter (42–240 BPM range)
    b, a = signal.butter(3, [0.7 / (fps / 2), 4 / (fps / 2)], btype="band")
    sig = signal.detrend(np.array(vals))
    filtered = signal.filtfilt(b, a, sig)
    peaks, _ = signal.find_peaks(filtered, distance=fps * 0.4)

    if len(peaks) < 2:
        return None

    intervals = np.diff([times[p] for p in peaks])
    bpm = 60.0 / np.mean(intervals)
    return bpm


def build_app(config_path: str = "config/config.yaml") -> FastAPI:
    config = load_config(config_path)
    paths = Paths.from_config(config)
    thresholds = config.get("thresholds", {"high": 0.6, "moderate": 0.3})
    predictor = Predictor(
        paths=paths,
        thresholds=thresholds,
        shap_top_k=int(config.get("explainability", {}).get("shap_top_k", 3)),
    )

    app = FastAPI(title="Diabetes Triage + HR Service", version=MODEL_VERSION)

    @app.get("/health")
    def health() -> Dict[str, str]:
        return {"status": "ok"}

    @app.get("/version")
    def version() -> Dict[str, Any]:
        return {
            "model_version": MODEL_VERSION,
            "policy_version": POLICY_VERSION,
            "thresholds": thresholds,
            "config": {
                k: v
                for k, v in config.items()
                if k in ["model", "calibration", "thresholds", "paths", "explainability"]
            },
        }

    @app.post("/score", response_model=ScoreResponse)
    def score(payload: QuestionnaireBase) -> ScoreResponse:
        record = payload.model_dump()
        p, band, drivers, triage_result = predictor.triage_one(record)
        return ScoreResponse(
            probability=p,
            risk_band=band,
            triage_result=triage_result,
            top_drivers=drivers,
            model_version=MODEL_VERSION,
            calibrated=predictor.use_calibration,
        )

    @app.post("/recommend", response_model=RecommendResponse)
    def recommend_endpoint(req: RecommendRequest) -> RecommendResponse:
        plan = recommend(
            req.triage_category, req.dosha_scores, req.key_answers, req.red_flags
        )
        return RecommendResponse(**plan)

    # 🔹 New HR endpoint
    @app.post("/hr")
    async def hr(video: UploadFile = File(...)) -> Dict[str, Any]:
        tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4")
        tmp.write(await video.read())
        tmp.close()

        bpm = process_video(tmp.name)
        if bpm is None:
            return JSONResponse({"error": "Could not compute HR. Provide 10s+ clear video."}, status_code=400)

        return {"bpm": round(float(bpm), 1)}

    return app


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", type=str, default="config/config.yaml")
    args = parser.parse_args()
    config = load_config(args.config)
    host = config.get("service", {}).get("host", "0.0.0.0")
    port = int(config.get("service", {}).get("port", 8000))
    app = build_app(args.config)
    uvicorn.run(app, host=host, port=port, log_level="info")


# Create app instance for ASGI servers
app = build_app()

if __name__ == "__main__":
    main()
