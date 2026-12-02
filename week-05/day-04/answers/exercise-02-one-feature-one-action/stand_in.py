"""For the course team: a stand-in for Spark, so that exercise 2's notebook runs without Databricks.

The course made up every value here. stand_in_train() makes 400 labelled returns of tax years 2020
and 2021 in the columns of course.returns.model_train; the replayed batch is built from them by
seed_replayed_batch.seed(), as the trainer builds the real one. No table, endpoint or model is used.

    python3 run_with_stand_in.py     # runs the notebook's cells with this stand-in
"""
import random

import pandas as pd

import seed_replayed_batch


def stand_in_train(rows: int = 400, seed: int = 11) -> pd.DataFrame:
    """Return made-up returns in the columns of course.returns.model_train."""
    rnd = random.Random(seed)
    out = []
    for i in range(rows):
        wages = round(rnd.lognormvariate(10.8, 0.5), 0)
        interest = round(rnd.expovariate(1 / 600), 0)
        other = round(rnd.expovariate(1 / 4000), 0)
        total = wages + interest + other
        agi = round(total * rnd.uniform(0.9, 1.0), 0)
        deduction = None if rnd.random() < 0.06 else round(rnd.uniform(12000, 30000), 0)
        tax = round(max(agi - (deduction or 0), 0) * rnd.uniform(0.08, 0.14), 0)
        withholding = round(tax * rnd.uniform(0.7, 1.2), 0)
        out.append({"case_id": 1000 + i, "tax_year": 2020 + i % 2, "filing_status": rnd.choice([1, 2, 2, 4]),
                    "wages_amt": wages, "taxable_interest_amt": interest, "other_income_amt": other,
                    "total_income": total, "agi_amt": agi, "deduction_amt": deduction, "total_tax_amt": tax,
                    "withholding_amt": withholding, "tax_to_agi": round(tax / agi, 4),
                    "deduction_to_agi": None if deduction is None else round(deduction / agi, 4),
                    "exam_changed_tax": "yes" if rnd.random() < 0.2 else "no"})
    return pd.DataFrame(out)


class Frame:
    """A stand-in for a Spark DataFrame: select() and toPandas() only."""

    def __init__(self, frame: pd.DataFrame) -> None:
        self.frame = frame

    def select(self, *columns: str) -> "Frame":
        """Return the named columns."""
        return Frame(self.frame[list(columns)])

    def toPandas(self) -> pd.DataFrame:  # noqa: N802  Spark's name
        """Return the rows as a pandas DataFrame."""
        return self.frame.copy()


class Spark:
    """A stand-in for the notebook's Spark session: table() reads the two made-up tables."""

    def __init__(self) -> None:
        train = stand_in_train()
        self.tables = {"course.returns.model_train": train,
                       "course.returns.replayed_batch": seed_replayed_batch.seed(train, lambda f: ["no"] * len(f))}

    def table(self, name: str) -> Frame:
        """Return the table of that name."""
        return Frame(self.tables[name])
