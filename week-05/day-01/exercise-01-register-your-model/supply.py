"""Given code for exercise 1: cell 2 runs it. It gives you a run to register, the same for every learner.

Week 4 logged its model without a model signature, and Unity Catalog refuses a model without one. So
this file trains the week 4 model again, the same way (a logistic regression on the twelve features of
course.returns.model_train), and logs it with a signature in a new run of your own experiment. It also
records the run's validation accuracy, as week 4 did. It registers nothing and changes no table: you
register the run in cell 3. Run again, it gives the same run. You do not need to read it.
"""
import mlflow
from mlflow.models import infer_signature

FEATURES = ["filing_status", "wages_amt", "taxable_interest_amt", "other_income_amt", "total_income", "agi_amt",
            "deduction_amt", "deduction_missing", "total_tax_amt", "withholding_amt", "tax_to_agi", "deduction_to_agi"]


def model_name(schema: str) -> str:
    """Return your model's three-part name, course.<schema>.case_selection_model.

    Args:
        schema: your schema in the course catalog, such as learner_07.
    """
    return f"course.{schema}.case_selection_model"


def rows(spark, table: str):
    """Return (X, y): a table's twelve feature columns and its label, for the returns that have a label."""
    df = spark.table(table).toPandas()
    df["deduction_missing"] = df["deduction_amt"].isna().astype(int)  # 1 where the deduction is empty
    df = df[df["exam_changed_tax"].notna()]                            # returns with a label only
    return df[FEATURES].fillna(0).astype(float), df["exam_changed_tax"]


def supply(spark, schema: str, experiment: str) -> dict:
    """Train the week 4 model, log it with a signature in a new run (or find the run made before), and return what cell 2 prints.

    Args:
        spark: the notebook's Spark session.
        schema: your schema in the course catalog, such as learner_07.
        experiment: the experiment that holds the new run.

    Returns:
        {"run_id": the new run's ID, "model": your model's three-part name}.
    """
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler

    mlflow.set_experiment(experiment)
    earlier = mlflow.search_runs(filter_string="tags.mlflow.runName = 'week-04-model-with-signature'",
                                 order_by=["start_time ASC"], max_results=1)
    if len(earlier):  # cell 2 ran before: give the same run again
        return {"run_id": earlier.iloc[0]["run_id"], "model": model_name(schema)}
    X, y = rows(spark, "course.returns.model_train")
    fitted = make_pipeline(StandardScaler(), LogisticRegression()).fit(X, y)
    Xv, yv = rows(spark, "course.returns.model_valid")
    with mlflow.start_run(run_name="week-04-model-with-signature") as run:
        mlflow.log_metric("validation_accuracy", float((fitted.predict(Xv) == yv).mean()))
        signature = infer_signature(X.head(5), fitted.predict(X.head(5)))
        try:
            mlflow.sklearn.log_model(fitted, name="model", signature=signature, input_example=X.head(1))
        except TypeError:  # an older MLflow names it artifact_path
            mlflow.sklearn.log_model(fitted, artifact_path="model", signature=signature, input_example=X.head(1))
    return {"run_id": run.info.run_id, "model": model_name(schema)}
