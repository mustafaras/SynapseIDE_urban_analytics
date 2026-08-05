# SPDX-FileCopyrightText: 2026 Mustafa Raşit Şahin
# SPDX-License-Identifier: Apache-2.0

"""Run and verify a deterministic synthetic urban-accessibility example."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
from typing import Any


EXAMPLE_DIR = Path(__file__).resolve().parent
THRESHOLD_M = 500.0
CRS = "EPSG:32635"


def read_points(path: Path, id_field: str) -> list[dict[str, Any]]:
    with path.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    return [
        {
            "id": row[id_field],
            "easting_m": float(row["easting_m"]),
            "northing_m": float(row["northing_m"]),
        }
        for row in rows
    ]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    digest.update(path.read_bytes())
    return digest.hexdigest()


def calculate() -> dict[str, Any]:
    demand_path = EXAMPLE_DIR / "data" / "demand_points.csv"
    stops_path = EXAMPLE_DIR / "data" / "service_stops.csv"
    demands = read_points(demand_path, "demand_id")
    stops = read_points(stops_path, "stop_id")

    records = []
    for demand in demands:
        candidates = sorted(
            (
                math.hypot(
                    demand["easting_m"] - stop["easting_m"],
                    demand["northing_m"] - stop["northing_m"],
                ),
                stop["id"],
            )
            for stop in stops
        )
        distance_m, stop_id = candidates[0]
        records.append(
            {
                "demand_id": demand["id"],
                "nearest_stop_id": stop_id,
                "distance_m": round(distance_m, 3),
                "covered": distance_m <= THRESHOLD_M,
            }
        )

    covered_count = sum(record["covered"] for record in records)
    return {
        "schema_version": 1,
        "method": "nearest-stop straight-line distance",
        "crs": CRS,
        "threshold_m": THRESHOLD_M,
        "input_sha256": {
            "data/demand_points.csv": sha256(demand_path),
            "data/service_stops.csv": sha256(stops_path),
        },
        "demand_count": len(records),
        "covered_count": covered_count,
        "coverage_rate": covered_count / len(records),
        "records": records,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--check",
        action="store_true",
        help="Compare the calculation with expected-results.json.",
    )
    args = parser.parse_args()
    result = calculate()

    if args.check:
        expected_path = EXAMPLE_DIR / "expected-results.json"
        expected = json.loads(expected_path.read_text(encoding="utf-8"))
        if result != expected:
            print("Reproducibility check failed.")
            print(json.dumps(result, indent=2, sort_keys=True))
            return 1
        print("Reproducibility check passed: 2/4 demand points covered (50%).")
        return 0

    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
