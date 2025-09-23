from __future__ import annotations

import argparse
import json
import random
from pathlib import Path
from typing import Dict, List

import numpy as np

RANDOM_STATE = 42
random.seed(RANDOM_STATE)
np.random.seed(RANDOM_STATE)


def choice(options: List[str]) -> str:
    return random.choice(options)


def simulate_row() -> Dict:
    row: Dict = {}
    # Existing fields
    row["thirst_freq"] = choice(["normal", "occasional", "constant"])
    row["urination_freq"] = choice(["normal", "inc", "frequent"])
    row["urine_quality"] = choice(["clear", "cloudy", "sticky"])
    row["appetite"] = choice(["normal", "inc_no_sweets", "inc_sweets"])
    row["weight_trend"] = choice(["loss", "stable_gain", "rapid_loss"])
    row["skin_infections"] = choice(["none", "occasional", "frequent"])
    row["neuropathy"] = choice(["none", "occasional", "frequent"])
    row["vision"] = choice(["clear", "occasional_blur", "frequent_blur"])
    row["energy"] = choice(["steady", "post_meal_fatigue", "constant_fatigue"])
    row["pulse_temp"] = choice(["balanced", "warm", "cool_irregular"])
    row["exercise"] = choice(["daily", "2_3_week", "rare_never"])
    row["sleep_hours"] = choice(["lt5", "5_7", "7_9"])
    row["insomnia"] = choice(["never", "occasionally", "frequently"])
    row["diet_type"] = choice(["balanced", "carb_processed", "protein_heavy"])
    row["sweets_freq"] = choice(["rare", "occasional", "frequent"])
    row["post_meal_feel"] = choice(["energized", "sluggish", "heavy"])
    row["reflux"] = choice(["never", "occasionally", "frequently"])
    row["late_night_meals"] = choice(["never", "occasionally", "frequently"])
    row["stress"] = choice(["low", "moderate", "high"])
    emo_pool = ["anxiety", "depression", "irritability", "mood_swings"]
    row["emotions"] = random.sample(emo_pool, k=random.randint(0, 2))
    row["stress_relief"] = choice(["regular", "occasional", "never"])
    row["family_history"] = choice(["none", "extended", "immediate"])
    row["ayur_temp"] = choice(["vata_cold", "pitta_warm", "kapha_balanced"])
    row["routine"] = choice(["very_consistent", "somewhat", "irregular"])

    # 🔹 New schema fields
    row["tired_frequently"] = choice(["yes", "no"])
    row["nervous_anxious"] = choice(["yes", "no"])
    row["leg_foot_pain"] = choice(["yes", "no"])
    row["burning_feet"] = choice(["yes", "no"])
    row["preference_sweets"] = choice(["yes", "no"])
    row["restlessness"] = choice(["yes", "no"])
    row["easy_exhaustion"] = choice(["yes", "no"])
    row["slow_healing_wounds"] = choice(["yes", "no"])
    row["urination_symptom"] = choice(["none", "burning", "itching", "pain"])

    # Construct risk logit
    logit = -2.0
    if row["thirst_freq"] == "constant":
        logit += 1.0
    if row["urination_freq"] == "frequent":
        logit += 1.0
    if row["sweets_freq"] == "frequent":
        logit += 0.9
    if row["family_history"] == "immediate":
        logit += 0.8
    if row["energy"] == "constant_fatigue":
        logit += 0.8
    if row["weight_trend"] == "rapid_loss":
        logit += 0.8
    if row["exercise"] == "rare_never":
        logit += 0.3
    if row["sleep_hours"] == "lt5":
        logit += 0.3
    if row["tired_frequently"] == "yes":
        logit += 0.5
    if row["burning_feet"] == "yes":
        logit += 0.7
    if row["slow_healing_wounds"] == "yes":
        logit += 0.6

    p = 1 / (1 + np.exp(-logit))
    label = 1 if random.random() < p else 0
    row["label"] = int(label)
    return row


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, default=2000)
    parser.add_argument("--out", type=str, default="data/responses.jsonl")
    args = parser.parse_args()

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as f:
        for _ in range(args.n):
            f.write(json.dumps(simulate_row(), ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
