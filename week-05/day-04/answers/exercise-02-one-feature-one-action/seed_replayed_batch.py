"""For the trainer, before class: build course.returns.replayed_batch, the replayed batch of exercise 2.

The course made up this batch. It holds three in four of the labelled returns of course.returns.model_train,
sampled in the same proportion with and without a deduction, each
sent as one successful request in the form of an inference table (the columns request_id,
event_time, status_code, request and response). One feature is changed on purpose: withholding_amt
is multiplied by 1.6. Every other feature keeps its value, so its two averages stay close.

In a Databricks notebook cell, from the course's Git folder:

    import sys
    sys.path.insert(0, "<this folder, from the notebook's folder>")
    import seed_replayed_batch
    seed_replayed_batch.write(spark, "models:/<the spare endpoint's model>@champion")

The model fills each response, as the endpoint would. No endpoint is called. Without a model URI,
each response holds the text "not scored". Run it once; it replaces the table.
"""
import json
import sys
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "exercise-02-one-feature-one-action"))
import drift  # noqa: E402  the exercise's given code: the twelve features, as the model reads them

SEEDED = "withholding_amt"
FACTOR = 1.6
FRACTION = 0.75
RANDOM_STATE = 7


def seed(train, predict=None):
    """Return the replayed batch as a pandas DataFrame, one row for each request.

    Args:
        train: course.returns.model_train as a pandas DataFrame.
        predict: a function from a DataFrame of features to a list of predictions, or None.

    Returns:
        A DataFrame with the columns request_id, event_time, status_code, request and response.
    """
    import pandas as pd

    labelled = train[train["exam_changed_tax"].notna()]
    every = drift.as_the_model_reads(labelled)
    # the same share of returns with and without a deduction, so that only the seeded feature moves far
    features = every.groupby("deduction_missing", group_keys=False).sample(frac=FRACTION, random_state=RANDOM_STATE)
    features[SEEDED] = (features[SEEDED] * FACTOR).round(0)  # the drift, seeded on purpose
    predictions = predict(features) if predict else ["not scored"] * len(features)
    start = datetime(2026, 12, 9, 14, 0, tzinfo=timezone.utc)
    rows = []
    for i, ((_, row), prediction) in enumerate(zip(features.iterrows(), predictions)):
        request = {"dataframe_split": {"columns": drift.FEATURES, "data": [[float(row[f]) for f in drift.FEATURES]]}}
        response = {"predictions": [prediction.item() if hasattr(prediction, "item") else prediction]}
        rows.append({"request_id": str(uuid.uuid5(uuid.NAMESPACE_URL, f"replayed-batch-{i}")),
                     "event_time": start + timedelta(seconds=30 * i), "status_code": 200,
                     "request": json.dumps(request), "response": json.dumps(response)})
    return pd.DataFrame(rows)


def write(spark, model_uri: str | None = None) -> None:
    """Build the batch from course.returns.model_train and write it as course.returns.replayed_batch."""
    predict = None
    if model_uri:
        import mlflow

        model = mlflow.pyfunc.load_model(model_uri)
        predict = lambda frame: list(model.predict(frame))  # noqa: E731
    batch = seed(spark.table(drift.TRAIN).toPandas(), predict)
    spark.createDataFrame(batch).write.mode("overwrite").option("overwriteSchema", "true").saveAsTable(drift.BATCH)
    print(f"{drift.BATCH}: {len(batch)} requests, {SEEDED} multiplied by {FACTOR}.")
