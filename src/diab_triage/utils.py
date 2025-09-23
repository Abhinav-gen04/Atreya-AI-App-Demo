from __future__ import annotations

import json
import logging
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple

import joblib
import yaml


LOGGER_NAME = "diab_triage"


def get_logger(name: str = LOGGER_NAME) -> logging.Logger:
    logger = logging.getLogger(name)
    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            fmt="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
    return logger


logger = get_logger()


def ensure_dir(path: str | Path) -> None:
    Path(path).mkdir(parents=True, exist_ok=True)


def read_jsonl(path: str | Path) -> List[Dict[str, Any]]:
    records: List[Dict[str, Any]] = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            records.append(json.loads(line))
    return records


def write_json(path: str | Path, obj: Any) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)


def save_joblib(path: str | Path, obj: Any) -> None:
    joblib.dump(obj, path)


def load_joblib(path: str | Path) -> Any:
    return joblib.load(path)


def load_config(path: str | Path) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def get_risk_band(probability: float, thresholds: Dict[str, float]) -> str:
    high = thresholds.get("high", 0.6)
    moderate = thresholds.get("moderate", 0.3)
    if probability >= high:
        return "high"
    if probability >= moderate:
        return "moderate"
    return "low"


# Versions (used by service)
MODEL_VERSION = "triage_v2"
POLICY_VERSION = "recommend_v2"


@dataclass
class Paths:
    data: Path
    artifacts_dir: Path
    reports_dir: Path

    @staticmethod
    def from_config(config: Dict[str, Any]) -> "Paths":
        p = config.get("paths", {})
        return Paths(
            data=Path(p.get("data", "data/responses.jsonl")),
            artifacts_dir=Path(p.get("artifacts_dir", "models/")),
            reports_dir=Path(p.get("reports_dir", "reports/")),
        ) 