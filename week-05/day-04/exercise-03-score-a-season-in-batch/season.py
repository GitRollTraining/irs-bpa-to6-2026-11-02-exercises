"""Given code for exercise 3: cells 1, 3, 4 and 5 use it. You do not need to read it.

It holds what the exercise's cells name but do not teach:

- the names: FEATURES (the twelve features of the week 4 model), SEASON (the season's table) and
  scores_table (your table of scores);
- as_the_model_reads: the twelve features of each row, in the form the model reads them, in Spark;
- make_twin: the twin of the week 4 model, built with Spark MLlib;
- get_score: the function the course wrote on Tuesday, word for word, as exercise 1's supply.py holds
  it, with the four names it reads: ENDPOINT_URL, token, COLUMNS and TIMEOUT_SECONDS;
- compare: the five returns of cell 5, each with the twin's label and the endpoint's label.

Nothing here pulls the season into pandas. It changes no table: cell 3 writes your table.
"""
from __future__ import annotations

from typing import Any

import requests
from pyspark.ml import Pipeline
from pyspark.ml.classification import LogisticRegression
from pyspark.ml.feature import IndexToString, StandardScaler, StringIndexer, VectorAssembler
from pyspark.sql import DataFrame
from pyspark.sql import functions as F

FEATURES = ["filing_status", "wages_amt", "taxable_interest_amt", "other_income_amt", "total_income", "agi_amt",
            "deduction_amt", "deduction_missing", "total_tax_amt", "withholding_amt", "tax_to_agi", "deduction_to_agi"]
LABEL = "exam_changed_tax"
SEASON = "course.returns.season_returns"
NEW_SEASON = 2022
# Five returns of the new season, 2022, that cell 5 sends to your endpoint.
CASES = [5099836, 5147350, 5384920, 5527462, 5670004]

ENDPOINT_URL = ""
token = ""
COLUMNS = list(FEATURES)
TIMEOUT_SECONDS = 30


def scores_table(schema: str) -> str:
    """Return your table of scores, course.<schema>.season_scores.

    Args:
        schema: your schema in the course catalog, such as learner_07.
    """
    return f"course.{schema}.season_scores"


def as_the_model_reads(frame: DataFrame, label: bool = False) -> DataFrame:
    """Return each row's case_id, tax_year and twelve features, and its label when label is True.

    Args:
        frame: a Spark DataFrame of returns, in the columns of course.returns.season_returns.
        label: True to keep the label, exam_changed_tax, for fitting. Rows to score need no label.

    Returns:
        A Spark DataFrame: deduction_missing is 1 where deduction_amt is empty, each empty amount is
        read as 0, and each feature is a double, as the week 4 model reads them.
    """
    kept = ["case_id", "tax_year"] + ([LABEL] if label else [])
    frame = frame.withColumn("deduction_missing", F.when(F.col("deduction_amt").isNull(), 1).otherwise(0))
    return frame.select(*kept, *[F.coalesce(F.col(f).cast("double"), F.lit(0.0)).alias(f) for f in FEATURES])


def make_twin() -> Pipeline:
    """Return the twin of the week 4 model, not yet fitted: the same steps, built with Spark MLlib.

    Week 4 fitted make_pipeline(StandardScaler(), LogisticRegression()) with scikit-learn. The twin's
    stages: the label "no" or "yes" as the number 0 or 1; the twelve features as one vector; each
    feature scaled to mean 0 and standard deviation 1; a logistic regression; and the predicted number
    back to "no" or "yes", in the column predicted.
    """
    return Pipeline(stages=[
        # "no" is 0 and "yes" is 1. Rows to score come without the label, and Spark then skips this stage.
        StringIndexer(inputCol=LABEL, outputCol="label", stringOrderType="alphabetAsc"),
        VectorAssembler(inputCols=FEATURES, outputCol="features"),
        StandardScaler(inputCol="features", outputCol="scaled", withMean=True, withStd=True),
        LogisticRegression(featuresCol="scaled", labelCol="label"),
        IndexToString(inputCol="prediction", outputCol="predicted", labels=["no", "yes"]),
    ])


def get_score(case: list) -> Any:
    """Send one return to the endpoint and return its score, or 'no score now' when the call fails.

    Args:
        case: one return's values, in the order of COLUMNS.

    Returns:
        The first value under predictions in the response; 'no score now' on a timeout or on any
        status code other than 200.
    """
    try:
        r = requests.post(
            ENDPOINT_URL,
            headers={'Authorization': f'Bearer {token}'},
            json={'dataframe_split': {'columns': COLUMNS, 'data': [case]}},
            timeout=TIMEOUT_SECONDS,
        )
    except requests.exceptions.Timeout:
        return 'no score now'
    if r.status_code != 200:
        return 'no score now'
    return r.json()['predictions'][0]


def connect(endpoint_name: str, host: str, secret_token: str) -> str:
    """Point get_score at the endpoint, and return the address it now calls.

    Args:
        endpoint_name: the endpoint's name, as the Serving page shows it.
        host: the workspace's address, with no https:// before it.
        secret_token: the class's token, read from the secret by cell 5.
    """
    global ENDPOINT_URL, token
    ENDPOINT_URL = f"https://{host}/serving-endpoints/{endpoint_name}/invocations"
    token = secret_token
    return ENDPOINT_URL


def compare(spark: Any, schema: str, endpoint_name: str, host: str, secret_token: str) -> list[dict]:
    """Return the five returns of CASES, each with the twin's label and the endpoint's label.

    Args:
        spark: the notebook's Spark session.
        schema: your schema, which holds season_scores (cell 3 writes it).
        endpoint_name: the endpoint's name.
        host: the workspace's address, with no https:// before it.
        secret_token: the class's token.

    Returns:
        One dict for each return: case_id, twin (from your table of scores) and endpoint (from
        get_score: "yes", "no" or "no score now").
    """
    connect(endpoint_name, host, secret_token)
    wanted = F.col("case_id").isin(CASES)
    twin = {r["case_id"]: r["predicted"]
            for r in spark.table(scores_table(schema)).filter(wanted).select("case_id", "predicted").collect()}
    rows = as_the_model_reads(spark.table(SEASON).filter(wanted)).collect()  # five rows only
    out = []
    for row in sorted(rows, key=lambda r: r["case_id"]):
        score = get_score([float(row[f]) for f in FEATURES])
        out.append({"case_id": row["case_id"], "twin": twin.get(row["case_id"], "not scored"), "endpoint": str(score)})
    return out
