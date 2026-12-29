import unittest
from pathlib import Path

import numpy as np

from run_analysis import evaluate, load_cohort, ridge_predict


ROOT = Path(__file__).resolve().parents[1]


class AnalysisTests(unittest.TestCase):
    def test_ridge_uses_training_fold_shape_and_predicts(self):
        train_x = np.array([[0.0], [1.0], [2.0], [3.0]])
        train_y = np.array([1.0, 3.0, 5.0, 7.0])
        predicted = ridge_predict(train_x, train_y, np.array([[4.0]]), alpha=1e-8)
        self.assertAlmostEqual(float(predicted[0]), 9.0, places=5)

    def test_benchmark_group_holdout_covers_each_specimen_once_per_model(self):
        rows = load_cohort(ROOT / "data" / "data.mat")
        summary, predictions = evaluate(rows)

        self.assertEqual(len(rows), 45)
        self.assertIn("Impedanz", rows[0])
        self.assertNotIn("log10_R_iso_start", rows[0])
        self.assertEqual(summary["groups"], 9)
        self.assertEqual(summary["specimens"], 45)
        self.assertEqual(len(predictions), 45 * 3)
        for model in summary["models"].values():
            self.assertEqual(model["n"], 45)
            self.assertTrue(np.isfinite(model["mae_h"]))
            self.assertTrue(np.isfinite(model["rmse_h"]))

        for model_name in summary["models"]:
            seen = [
                row
                for row in predictions
                if row["model"] == model_name
            ]
            self.assertEqual(len({(r["group"], r["specimen"]) for r in seen}), 45)


if __name__ == "__main__":
    unittest.main()
