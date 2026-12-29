#!/usr/bin/env python3
"""Reproduce the grouped hold-out benchmark for stator-insulation aging."""

from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path
from typing import Any

import numpy as np
from scipy.io import loadmat


GROUP_PATTERN = re.compile(r"T([1-3])_U([1-3])$")
THERMAL_STRESS = {1: (215.0, 288.0), 2: (235.0, 96.0), 3: (255.0, 24.0)}
ELECTRICAL_STRESS = {1: (1.0, 1.0), 2: (1.25, 0.5), 3: (1.5, 0.2)}
FEATURES = (
    "Impedanz",
    "Induktivitaet",
    "Kapazitaet",
    "Temperatur",
    "k_PI_sm",
)


def _finite_vector(value: Any, expected: int, name: str) -> np.ndarray:
    vector = np.asarray(value, dtype=float).reshape(-1)
    if vector.size != expected:
        raise ValueError(f"{name} must contain {expected} specimen values, got {vector.size}")
    if not np.all(np.isfinite(vector)):
        raise ValueError(f"{name} contains missing or non-finite specimen values")
    return vector


def load_cohort(data_path: Path) -> list[dict[str, Any]]:
    """Load per-specimen first-cycle readings and remaining life from the public MAT file."""
    data = loadmat(data_path, squeeze_me=True, struct_as_record=False)["data"]
    rows: list[dict[str, Any]] = []
    for group_name in data._fieldnames:
        match = GROUP_PATTERN.fullmatch(group_name)
        if match is None:
            continue
        thermal_id, electrical_id = map(int, match.groups())
        group = getattr(data, group_name)
        cycle = getattr(group, "cyc01", None)
        if cycle is None or not getattr(cycle, "_fieldnames", []):
            raise ValueError(f"{group_name} is missing the cycle-01 measurement struct")

        life = np.asarray(group.Lifetime, dtype=float).reshape(-1)
        if life.size != 5:
            raise ValueError(f"{group_name} must contain five specimen lifetime labels")
        if not np.all(np.isfinite(life)):
            raise ValueError(f"{group_name}.Lifetime contains missing or non-finite labels")

        raw_features: dict[str, np.ndarray] = {}
        for feature in FEATURES:
            raw_features[feature] = _finite_vector(
                getattr(cycle, feature), 5, f"{group_name}.{feature}"
            )

        thermal_c, thermal_hours = THERMAL_STRESS[thermal_id]
        voltage_kv, voltage_hours = ELECTRICAL_STRESS[electrical_id]
        elapsed_hours = thermal_hours + voltage_hours
        remaining_life = life - elapsed_hours
        if not np.all(np.isfinite(remaining_life)) or np.any(remaining_life <= 0):
            raise ValueError(f"{group_name} has invalid cycle-01 remaining-life labels")

        for specimen_index in range(5):
            row: dict[str, Any] = {
                "group": group_name,
                "specimen": specimen_index + 1,
                "thermal_stress_C": thermal_c,
                "voltage_stress_kV": voltage_kv,
                "elapsed_after_cycle01_h": elapsed_hours,
                "total_life_h": float(life[specimen_index]),
                "remaining_life_h": float(remaining_life[specimen_index]),
            }
            row.update(
                {name: float(values[specimen_index]) for name, values in raw_features.items()}
            )
            rows.append(row)

    if len(rows) != 45 or len({row["group"] for row in rows}) != 9:
        raise ValueError(f"Expected 45 specimens in nine stress groups; loaded {len(rows)}")
    return rows


def _design_matrix(rows: list[dict[str, Any]], feature_names: tuple[str, ...]) -> np.ndarray:
    return np.asarray([[row[name] for name in feature_names] for row in rows], dtype=float)


def ridge_predict(
    train_x: np.ndarray, train_y: np.ndarray, test_x: np.ndarray, alpha: float = 1.0
) -> np.ndarray:
    """Fit standardized ridge regression using training-fold statistics only."""
    train_x = np.asarray(train_x, dtype=float)
    test_x = np.asarray(test_x, dtype=float)
    train_y = np.asarray(train_y, dtype=float)
    if train_x.ndim != 2 or test_x.ndim != 2 or train_x.shape[1] != test_x.shape[1]:
        raise ValueError("Training and test matrices must be 2-D with equal feature counts")
    if train_x.shape[0] != train_y.size or train_x.shape[0] == 0:
        raise ValueError("Training features and labels must have matching nonzero row counts")

    means = np.mean(train_x, axis=0)
    scales = np.std(train_x, axis=0)
    scales[scales == 0] = 1.0
    train_z = (train_x - means) / scales
    test_z = (test_x - means) / scales
    y_mean = float(np.mean(train_y))
    centered_y = train_y - y_mean
    coefficients = np.linalg.solve(
        train_z.T @ train_z + alpha * np.eye(train_z.shape[1]), train_z.T @ centered_y
    )
    return y_mean + test_z @ coefficients


def _metrics(actual: np.ndarray, predicted: np.ndarray) -> dict[str, float]:
    errors = predicted - actual
    denominator = np.maximum(np.abs(actual) + np.abs(predicted), np.finfo(float).eps)
    ss_total = float(np.sum((actual - np.mean(actual)) ** 2))
    return {
        "n": int(actual.size),
        "mae_h": float(np.mean(np.abs(errors))),
        "rmse_h": float(np.sqrt(np.mean(errors**2))),
        "smape_pct": float(np.mean(200.0 * np.abs(errors) / denominator)),
        "r2": float(1.0 - np.sum(errors**2) / ss_total) if ss_total > 0 else float("nan"),
    }


def evaluate(rows: list[dict[str, Any]]) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    """Leave one entire temperature-voltage group out; score each specimen once."""
    stress_features = ("thermal_stress_C", "voltage_stress_kV")
    enriched_features = stress_features + FEATURES
    actual = np.asarray([row["remaining_life_h"] for row in rows], dtype=float)
    groups = sorted({row["group"] for row in rows})
    predictions: dict[str, np.ndarray] = {
        "training_median": np.full(len(rows), np.nan),
        "stress_ridge": np.full(len(rows), np.nan),
        "sensor_stress_ridge": np.full(len(rows), np.nan),
    }
    fold_rows: list[dict[str, Any]] = []

    for held_out in groups:
        test_indices = [i for i, row in enumerate(rows) if row["group"] == held_out]
        train_indices = [i for i, row in enumerate(rows) if row["group"] != held_out]
        train_rows = [rows[i] for i in train_indices]
        test_rows = [rows[i] for i in test_indices]
        train_y = np.log(np.asarray([row["remaining_life_h"] for row in train_rows]))
        stress_train = _design_matrix(train_rows, stress_features)
        stress_test = _design_matrix(test_rows, stress_features)
        enriched_train = _design_matrix(train_rows, enriched_features)
        enriched_test = _design_matrix(test_rows, enriched_features)

        fold_predictions = {
            "training_median": np.full(
                len(test_indices),
                float(np.median([r["remaining_life_h"] for r in train_rows])),
            ),
            "stress_ridge": np.exp(ridge_predict(stress_train, train_y, stress_test)),
            "sensor_stress_ridge": np.exp(
                ridge_predict(enriched_train, train_y, enriched_test)
            ),
        }
        for model, values in fold_predictions.items():
            values_array = np.asarray(values, dtype=float)
            predictions[model][test_indices] = values_array
            for index, prediction in zip(test_indices, values_array):
                fold_rows.append(
                    {
                        "group": rows[index]["group"],
                        "specimen": rows[index]["specimen"],
                        "model": model,
                        "actual_remaining_life_h": actual[index],
                        "predicted_remaining_life_h": float(prediction),
                        "absolute_error_h": float(abs(prediction - actual[index])),
                    }
                )

    summary = {
        "validation": "leave-one-temperature-voltage-stress-group-out",
        "landmark": "cycle 01, after one complete thermal/electrical stress cycle",
        "groups": len(groups),
        "specimens": len(rows),
        "ridge_alpha": 1.0,
        "models": {name: _metrics(actual, values) for name, values in predictions.items()},
        "per_group_mae_h": {},
    }
    for group in groups:
        indices = [i for i, row in enumerate(rows) if row["group"] == group]
        summary["per_group_mae_h"][group] = {
            name: float(np.mean(np.abs(predictions[name][indices] - actual[indices])))
            for name in predictions
        }
    return summary, fold_rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=Path("data/data.mat"))
    parser.add_argument("--output-dir", type=Path, default=Path("results"))
    args = parser.parse_args()
    if not args.data.is_file():
        raise FileNotFoundError(
            f"Benchmark file not found: {args.data}. See data/README.md for its source."
        )
    rows = load_cohort(args.data)
    summary, predictions = evaluate(rows)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir / "metrics.json").write_text(
        json.dumps(summary, indent=2, allow_nan=False) + "\n", encoding="utf-8"
    )
    with (args.output_dir / "predictions.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(predictions[0]))
        writer.writeheader()
        writer.writerows(predictions)
    print(json.dumps(summary, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
