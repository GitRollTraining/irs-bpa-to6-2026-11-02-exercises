"""Given code for exercise 2: cell 2 runs it. It makes sure that your model in the course catalog has
a version with the alias champion, so that this exercise starts the same way for every learner.

If exercise 1 already gave a version of your model the alias champion, it changes nothing. If not, it
fits the course's model (week 4's logistic regression, on the twelve features marked before, from
course.returns.model_train), logs it with a signature, registers it as the next version of your model
and gives that version the alias champion. It changes no table. You do not need to read it.
"""
import mlflow
from mlflow.exceptions import MlflowException
from mlflow.models import infer_signature

FEATURES = ["filing_status", "wages_amt", "taxable_interest_amt", "other_income_amt", "total_income", "agi_amt",
            "deduction_amt", "deduction_missing", "total_tax_amt", "withholding_amt", "tax_to_agi", "deduction_to_agi"]


def names(schema: str) -> tuple[str, str]:
    """Return (model, endpoint): your model's three-part name and the name your endpoint takes.

    Args:
        schema: your schema in the course catalog, such as learner_07.

    Returns:
        The model's full name, course.<schema>.case_selection_model, and the endpoint's name,
        <schema with hyphens>-case-selection, such as learner-07-case-selection.
    """
    return f"course.{schema}.case_selection_model", f"{schema.replace('_', '-')}-case-selection"


def champion_version(client: mlflow.MlflowClient, model: str) -> str | None:
    """Return the version number the alias champion names on the model, or None if there is none."""
    try:
        return str(client.get_model_version_by_alias(model, "champion").version)
    except MlflowException:
        return None


def fit_course_model(spark):
    """Return (model, X): week 4's logistic regression, fitted on the training set, and its feature rows."""
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler

    train = spark.table("course.returns.model_train").toPandas()
    train["deduction_missing"] = train["deduction_amt"].isna().astype(int)  # Monday's flag: 1 where empty
    train = train[train["exam_changed_tax"].notna()]                         # returns with a label only
    X = train[FEATURES].fillna(0).astype(float)                              # an empty amount read as 0
    model = make_pipeline(StandardScaler(), LogisticRegression())
    model.fit(X, train["exam_changed_tax"])
    return model, X


def supply(spark, schema: str, experiment: str) -> dict:
    """Make sure the alias champion names a version of your model, and return what cell 2 prints.

    Args:
        spark: the notebook's Spark session.
        schema: your schema in the course catalog, such as learner_07.
        experiment: the experiment that holds the course model's run, if one is made.

    Returns:
        {"model": ..., "endpoint": ..., "champion": the version number, "made": True if this call
        registered it}.
    """
    mlflow.set_registry_uri("databricks-uc")
    client = mlflow.MlflowClient()
    model, endpoint = names(schema)
    found = champion_version(client, model)
    if found is not None:
        return {"model": model, "endpoint": endpoint, "champion": found, "made": False}
    spark.sql(f"CREATE SCHEMA IF NOT EXISTS course.{schema}")
    fitted, X = fit_course_model(spark)
    mlflow.set_experiment(experiment)
    with mlflow.start_run(run_name="course-model-for-week-05"):
        signature = infer_signature(X.head(5), fitted.predict(X.head(5)))
        try:
            info = mlflow.sklearn.log_model(fitted, name="model", signature=signature, input_example=X.head(1))
        except TypeError:  # an older MLflow names it artifact_path
            info = mlflow.sklearn.log_model(fitted, artifact_path="model", signature=signature,
                                            input_example=X.head(1))
    version = mlflow.register_model(info.model_uri, model).version
    client.set_registered_model_alias(model, "champion", version)
    return {"model": model, "endpoint": endpoint, "champion": str(version), "made": True}
