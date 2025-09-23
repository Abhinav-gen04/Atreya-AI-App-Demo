#!/usr/bin/env python3
import json
import pathlib
import sys
import time
from typing import Dict

import requests

BASE_URL = "http://localhost:8000"
EXAMPLES_DIR = pathlib.Path(__file__).parent.parent / "examples" / "requests"
EXPECTED = {
    "minimal.json": "minimal_risk",
    "prediabetic.json": "pre_diabetic",
    "type2.json": "type2_diabetes",
    "type1.json": "type1_diabetes",
}

def wait_for_health(timeout_s: int = 10) -> None:
    start = time.time()
    while time.time() - start < timeout_s:
        try:
            r = requests.get(f"{BASE_URL}/health", timeout=2)
            if r.status_code == 200:
                return
        except Exception:
            time.sleep(0.5)
    print("API not healthy; ensure it's running: python -m src.diab_triage.service --config config/config.yaml")
    sys.exit(1)


def run_one(file_path: pathlib.Path) -> Dict:
    payload = json.loads(file_path.read_text(encoding="utf-8"))
    r = requests.post(f"{BASE_URL}/score", json=payload, timeout=10)
    r.raise_for_status()
    return r.json()


def main() -> None:
    wait_for_health()
    print("Posting example requests:\n")
    for fname, expected in EXPECTED.items():
        fpath = EXAMPLES_DIR / fname
        result = run_one(fpath)
        got = result["triage_result"]["category"]
        status = "OK" if got == expected else f"MISMATCH (got {got})"
        print(f"- {fname:15s} -> expected: {expected:15s} | got: {got:15s} | {status}")
    print("\nDone.")

if __name__ == "__main__":
    main() 