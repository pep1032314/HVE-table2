#!/usr/bin/env python3
# Copyright (c) 2026 Microsoft Corporation. All rights reserved.
# SPDX-License-Identifier: MIT
"""Generate fictional health claims cost fixtures; no real records are used."""

import argparse
import csv
import random
from pathlib import Path

COMPONENTS = ("assessor", "specialist", "administration", "exception", "rework",
              "service_fee", "infrastructure", "integration", "governance")
SCENARIOS = ("routine", "billing_exception", "policy_exception", "clinical_gap")
BANDS = ("low", "medium", "high")


def generate(count: int, seed: int) -> tuple[list[dict], list[dict]]:
    """Construct claim and cost tables with intentional invalid fixtures."""
    if count < 20:
        raise ValueError("At least 20 claim rows are required for the fixtures")
    randomizer = random.Random(seed)
    claims, costs = [], []
    for index in range(count):
        arm = ("baseline", "demonstration")[index % 2]
        claim_id = f"fictional-{index:03d}"
        claim = dict(claim_id=claim_id, measurement_arm=arm, period_start="2026-11-01",
                     period_end="2026-11-30", workflow="cashless_inpatient",
                     complexity_band=BANDS[(index // 2) % 3], assessment_status="assessed",
                     scenario=SCENARIOS[index % 4], quality_case="normal")
        if index in (12, 13):
            claim["quality_case"] = "boundary"
        if index >= 14 and index < 20:
            claim["quality_case"] = "invalid"
        if index == 14:
            claim["period_start"] = "not-a-date"
        if index == 15:
            claim["period_start"], claim["period_end"] = "2026-12-01", "2026-11-30"
        if index == 16:
            claim["workflow"] = "unsupported"
        if index == 17:
            claim["scenario"] = ""
        if index == 19:
            claim["assessment_status"] = "unresolved"
        if index == 14:
            claim["claim_id"] = claims[12]["claim_id"]
            claim_id = claim["claim_id"]
        claims.append(claim)
        for component in COMPONENTS:
            if index == 16 and component == "governance":
                continue
            amount = randomizer.randint(100, 900)
            if index == 12 and component == "assessor":
                amount = 0
            if index == 13 and component == "assessor":
                amount = "0.01"
            if index == 18 and component == "assessor":
                amount = -1
            costs.append(dict(claim_id=claim_id, measurement_arm=arm, component=component,
                              amount="not-a-number" if index == 17 and component == "rework" else f"{amount:.2f}" if isinstance(amount, int) else amount,
                              currency="USD" if index == 15 and component == "assessor" else "THB", amount_basis="allocated" if component in
                              COMPONENTS[5:] else "direct", amount_status="estimated"))
    # Duplicate and orphan entries exercise relational quality checks.
    duplicate = costs[-1].copy()
    costs.append(duplicate)
    orphan = costs[-2].copy()
    orphan["claim_id"] = "fictional-orphan"
    costs.append(orphan)
    return claims, costs


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", type=int, default=20)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output-dir", type=Path, default=Path.cwd())
    args = parser.parse_args()
    claims, costs = generate(args.rows, args.seed)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    if any((args.output_dir / name).exists() for name in ("synthetic-claims.csv", "synthetic-costs.csv")):
        parser.error("Output files already exist; use a new directory")
    for name, rows in (("synthetic-claims.csv", claims), ("synthetic-costs.csv", costs)):
        with (args.output_dir / name).open("x", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
    print(f"Generated {len(claims)} claims and {len(costs)} cost entries")


if __name__ == "__main__":
    main()
