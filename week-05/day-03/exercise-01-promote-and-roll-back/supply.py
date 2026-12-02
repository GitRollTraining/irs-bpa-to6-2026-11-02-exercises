"""Given code for exercise 1: cell 2 runs it. It makes sure that every learner starts the same way.

1. Your model has a version with the alias champion. If no version has it, this file registers the
   course's model (week 4's logistic regression on its twelve features) and gives it champion.
2. The retrained model is ready to register: week 4's model trained again with one feature added,
   logged with a signature in a run of your own experiment. Run again, it gives the same run.
3. Your endpoint exists. If no endpoint has your endpoint's name, this file starts one that serves
   the champion version. It does not wait for it.

It registers nothing else and changes no table. You do not need to read it.
"""
import mlflow
from mlflow.exceptions import MlflowException
from mlflow.models import infer_signature

FEATURES = ["filing_status", "wages_amt", "taxable_interest_amt", "other_income_amt", "total_income", "agi_amt",
            "deduction_amt", "deduction_missing", "total_tax_amt", "withholding_amt", "tax_to_agi", "deduction_to_agi"]
ADDED = "withholding_to_tax"  # the one feature the retrained model adds: withholding divided by total tax
RUN_NAME = "retrained-for-week-05-day-03"


def endpoint_name(model_name: str) -> str:
    """Return the name of your endpoint, from your model's three-part name.

    Args:
        model_name: course.<schema>.case_selection_model, such as course.learner_07.case_selection_model.

    Returns:
        <schema with hyphens>-case-selection, such as learner-07-case-selection.
    """
    return f"{model_name.split('.')[1].replace('_', '-')}-case-selection"


def rows(spark, features: list[str]):
    """Return (X, y): the training set's feature columns and its label, for the returns that have a label.

    Args:
        spark: the notebook's Spark session.
        features: the columns to return.

    Returns:
        The feature rows, an empty amount read as 0, and the label exam_changed_tax.
    """
    df = spark.table("course.returns.model_train").toPandas()
    df["deduction_missing"] = df["deduction_amt"].isna().astype(int)  # 1 where the deduction line is empty
    tax = df["total_tax_amt"].fillna(0)
    df[ADDED] = (df["withholding_amt"].fillna(0) / tax.where(tax > 0)).fillna(0)  # 0 where there is no tax
    df = df[df["exam_changed_tax"].notna()]                            # returns with a label only
    return df[features].fillna(0).astype(float), df["exam_changed_tax"]


def fit_and_log(spark, features: list[str], run_name: str) -> str:
    """Fit week 4's logistic regression on the features, log it with a signature, and return the run's ID.

    Args:
        spark: the notebook's Spark session.
        features: the columns the model reads.
        run_name: the name of the new run.

    Returns:
        The ID of the run that holds the model, under the artifact path model.
    """
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler

    X, y = rows(spark, features)
    model = make_pipeline(StandardScaler(), LogisticRegression())
    model.fit(X, y)
    with mlflow.start_run(run_name=run_name) as run:
        signature = infer_signature(X.head(5), model.predict(X.head(5)))
        try:
            mlflow.sklearn.log_model(model, name="model", signature=signature, input_example=X.head(1))
        except TypeError:  # an older MLflow names it artifact_path
            mlflow.sklearn.log_model(model, artifact_path="model", signature=signature, input_example=X.head(1))
        return run.info.run_id


def champion_version(client: mlflow.MlflowClient, model_name: str) -> str | None:
    """Return the version number the alias champion names, or None if no version has it.

    Args:
        client: an MLflow client on the Unity Catalog registry.
        model_name: your model's three-part name.

    Returns:
        The version number as text, or None.
    """
    try:
        return str(client.get_model_version_by_alias(model_name, "champion").version)
    except MlflowException:
        return None


def retrained_run(experiment: str, spark) -> str:
    """Return the ID of the retrained model's run, made now if no run of that name is in the experiment.

    Args:
        experiment: the experiment that holds the run.
        spark: the notebook's Spark session.

    Returns:
        The run's ID.
    """
    mlflow.set_experiment(experiment)
    found = mlflow.search_runs(experiment_names=[experiment], filter_string=f"tags.mlflow.runName = '{RUN_NAME}'",
                               output_format="list")
    return found[0].info.run_id if found else fit_and_log(spark, FEATURES + [ADDED], RUN_NAME)


def last_good(client: mlflow.MlflowClient, model_name: str, retrained: str) -> str:
    """Return the version to roll back to: the champion version, unless it is the retrained model's version.

    Args:
        client: an MLflow client on the Unity Catalog registry.
        model_name: your model's three-part name.
        retrained: the ID of the retrained model's run.

    Returns:
        The champion version if its run is not the retrained run; else the newest version from another run.
    """
    champion = champion_version(client, model_name)
    versions = client.search_model_versions(f"name='{model_name}'")
    others = sorted((int(v.version) for v in versions if v.run_id != retrained), reverse=True)
    if champion is not None and champion in [str(n) for n in others]:
        return champion
    return str(others[0])


def ensure_endpoint(model_name: str, endpoint: str, version: str) -> str:
    """Start an endpoint that serves the version if none has that name, and return a line about it.

    Args:
        model_name: your model's three-part name.
        endpoint: your endpoint's name.
        version: the version a new endpoint serves.

    Returns:
        One line: the endpoint was there, or it is being made now.
    """
    from databricks.sdk import WorkspaceClient
    from databricks.sdk.errors import NotFound
    from databricks.sdk.service.serving import EndpointCoreConfigInput, ServedEntityInput

    w = WorkspaceClient()
    try:
        w.serving_endpoints.get(endpoint)
        return f"Your endpoint: {endpoint}"
    except NotFound:
        w.serving_endpoints.create(name=endpoint, config=EndpointCoreConfigInput(served_entities=[ServedEntityInput(
            entity_name=model_name, entity_version=version, workload_size="Small", scale_to_zero_enabled=True)]))
        return f"Your endpoint: {endpoint}. The course made it now. It takes about 8 minutes to become ready."


def supply(spark, schema: str, experiment: str) -> dict:
    """Make sure the start is in place for exercise 1, and return what cell 2 prints and later cells use.

    Args:
        spark: the notebook's Spark session.
        schema: your schema in the course catalog, such as learner_07.
        experiment: the experiment that holds the course's runs.

    Returns:
        {"model", "endpoint", "last_good": the version to roll back to, "run_id": the retrained model's run,
        "endpoint_line": a line about the endpoint}.
    """
    model_name = f"course.{schema}.case_selection_model"
    mlflow.set_registry_uri("databricks-uc")
    client = mlflow.MlflowClient()
    mlflow.set_experiment(experiment)
    if champion_version(client, model_name) is None and not client.search_model_versions(f"name='{model_name}'"):
        spark.sql(f"CREATE SCHEMA IF NOT EXISTS course.{schema}")
        course_run = fit_and_log(spark, FEATURES, "course-model-for-week-05")
        version = mlflow.register_model(f"runs:/{course_run}/model", model_name).version
        client.set_registered_model_alias(model_name, "champion", version)
    run_id = retrained_run(experiment, spark)
    good = last_good(client, model_name, run_id)
    if champion_version(client, model_name) is None:
        client.set_registered_model_alias(model_name, "champion", good)
    endpoint = endpoint_name(model_name)
    return {"model": model_name, "endpoint": endpoint, "last_good": good, "run_id": run_id,
            "endpoint_line": ensure_endpoint(model_name, endpoint, good)}
