"""Given code for exercise 2: cell 1 runs it. You do not need to read it.

It reads the two sets that the exercise compares, as the model reads them:

- the training data, course.returns.model_train;
- the replayed batch, course.returns.replayed_batch: one row for each request, with the request's
  JSON text in the column `request`, as an inference table keeps it.

It takes the twelve features out of each request, and gives both sets the same form: the flag
deduction_missing (1 where the deduction is empty) and each empty amount read as 0. The comparison
itself is in cell 2 of the notebook, where you can read it.
"""
import json

FEATURES = ["filing_status", "wages_amt", "taxable_interest_amt", "other_income_amt", "total_income", "agi_amt",
            "deduction_amt", "deduction_missing", "total_tax_amt", "withholding_amt", "tax_to_agi", "deduction_to_agi"]
TRAIN = "course.returns.model_train"
BATCH = "course.returns.replayed_batch"


def as_the_model_reads(frame):
    """Return the twelve features of each row, in the form the model reads them.

    Args:
        frame: a pandas DataFrame of returns, with the amounts of Form 1040 as columns.

    Returns:
        A pandas DataFrame with the twelve FEATURES as columns, each a number.
    """
    frame = frame.copy()
    if "deduction_missing" not in frame.columns:
        frame["deduction_missing"] = frame["deduction_amt"].isna().astype(int)  # 1 where the deduction is empty
    return frame[FEATURES].fillna(0).astype(float)  # an empty amount read as 0


def rows_of(request: str) -> list[dict]:
    """Return the rows of one request's JSON text, one dict for each return in it.

    Args:
        request: the request's JSON text, with the key dataframe_split (columns and rows) or
            dataframe_records (one dict for each row).

    Returns:
        A list of dicts, each from a feature's name to its value.
    """
    body = json.loads(request)
    if "dataframe_split" in body:
        split = body["dataframe_split"]
        return [dict(zip(split["columns"], row)) for row in split["data"]]
    return list(body["dataframe_records"])


def load(spark) -> tuple:
    """Return (train, batch): the training data and the replayed batch, as the model reads them.

    Args:
        spark: the notebook's Spark session.

    Returns:
        Two pandas DataFrames with the twelve FEATURES as columns: the training returns that have a
        label, and the returns in the batch's requests.
    """
    import pandas as pd

    train = spark.table(TRAIN).toPandas()
    train = train[train["exam_changed_tax"].notna()]  # returns with a label only, as the model was trained
    requests = spark.table(BATCH).select("request").toPandas()["request"]
    batch = pd.DataFrame([row for request in requests for row in rows_of(request)])
    return as_the_model_reads(train), as_the_model_reads(batch)
