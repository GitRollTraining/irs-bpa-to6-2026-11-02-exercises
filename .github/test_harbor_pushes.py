# /// script
# requires-python = ">=3.12,<3.13"
# dependencies = ["pandas==3.1.1", "scikit-learn==1.9.1", "shap==0.54.1"]
# ///
"""Run the given explanation cell outside Databricks on a four-row synthetic fixture."""
import unittest
from pathlib import Path

import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.tree import DecisionTreeClassifier

source = (Path(__file__).resolve().parents[1] / "week-04/day-05/notebook.py").read_text()
cell, = (cell for cell in source.split("# COMMAND ----------") if "\ndef pushes(" in cell)
namespace = {}
exec(compile(cell, "notebook.py (explanation cell)", "exec"), namespace)
pushes = namespace["pushes"]


class ExplanationTests(unittest.TestCase):
    X = pd.DataFrame({"amount": [0., 1., 2., 3.]})

    def test_same_change_score_has_the_same_positive_push_for_each_encoding(self):
        for estimator in (LogisticRegression(), DecisionTreeClassifier(max_depth=1, random_state=0)):
            contributions = []
            for labels, options in ((["no change"] * 2 + ["change"] * 2, {}),
                                    ([0, 0, 1, 1], {}),
                                    ([1, 1, 0, 0], {"change_label": 0})):
                with self.subTest(estimator=type(estimator).__name__, labels=labels):
                    model = make_pipeline(StandardScaler(), estimator).fit(self.X, labels)
                    table = pushes(model, self.X, self.X.tail(1), **options)
                    self.assertEqual(table["feature"].tolist(), ["amount"])
                    self.assertEqual(table["value"].tolist(), [3.0])
                    push = table["push"].item()
                    self.assertGreater(push, 0)
                    contributions.append(push)
            self.assertEqual(len(set(contributions)), 1)

    def test_changed_feature_space_requires_its_own_named_dataframes(self):
        model = make_pipeline(PolynomialFeatures(), LogisticRegression()).fit(self.X, [0, 0, 1, 1])
        with self.assertRaisesRegex(ValueError, "transformed training and return DataFrames"):
            pushes(model, self.X, self.X.tail(1))


if __name__ == "__main__":
    unittest.main()
