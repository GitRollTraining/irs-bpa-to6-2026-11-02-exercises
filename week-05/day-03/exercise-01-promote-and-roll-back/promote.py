"""Given code for exercise 1: cells 3 to 6 run it. It registers the retrained model once, reads your endpoint, and points it at the
version that the alias champion names. You do not need to read it.

An endpoint takes no new version while an update is in progress, so point_endpoint changes nothing
then and says to run the cell again later.
"""
import mlflow


def register_once(model_name: str, run_id: str) -> tuple[mlflow.MlflowClient, str]:
    """Register the run's model as a new version of your model, once, and return a client and the version.

    Args:
        model_name: your model's three-part name.
        run_id: the ID of the retrained model's run.

    Returns:
        (an MLflow client on the Unity Catalog registry, the version number registered from the run).
        A second call registers nothing new and returns the same version.
    """
    mlflow.set_registry_uri("databricks-uc")
    client = mlflow.MlflowClient()
    before = [v.version for v in client.search_model_versions(f"name='{model_name}'") if v.run_id == run_id]
    version = before[0] if before else mlflow.register_model(f"runs:/{run_id}/model", model_name).version
    return client, str(version)


def endpoint_facts(endpoint: str) -> dict | None:
    """Return your endpoint as the workspace holds it, or None when no endpoint has that name.

    Args:
        endpoint: your endpoint's name.

    Returns:
        {"version": the version it serves now, "pending": the version it is changing to or None,
        "ready": READY or NOT_READY, "update": NOT_UPDATING, IN_PROGRESS or UPDATE_FAILED}.
    """
    from databricks.sdk import WorkspaceClient
    from databricks.sdk.errors import NotFound

    try:
        e = WorkspaceClient().serving_endpoints.get(endpoint)
    except NotFound:
        return None
    now = e.config.served_entities if e.config and e.config.served_entities else []
    pending = e.pending_config.served_entities if e.pending_config and e.pending_config.served_entities else []
    return {"version": str(now[0].entity_version) if now else None,
            "pending": str(pending[0].entity_version) if pending else None,
            "ready": e.state.ready.value if e.state and e.state.ready else None,
            "update": e.state.config_update.value if e.state and e.state.config_update else None}


def served(endpoint: str) -> str:
    """Return one line: the version your endpoint serves now, and whether it is changing.

    Args:
        endpoint: your endpoint's name.

    Returns:
        Such as "Your endpoint serves version 1. It is changing to version 2."
    """
    f = endpoint_facts(endpoint)
    if f is None:
        return f"No endpoint named {endpoint}. Run cell 2 again."
    if f["version"] is None:
        return f"Your endpoint serves no version yet. It is changing to version {f['pending']}."
    if f["update"] == "IN_PROGRESS":
        return f"Your endpoint serves version {f['version']}. It is changing to version {f['pending']}."
    if f["update"] == "UPDATE_FAILED":
        return f"Your endpoint serves version {f['version']}. Its last change failed. Tell the trainer."
    return f"Your endpoint serves version {f['version']}. It is not changing."


def point_endpoint(model_name: str, endpoint: str) -> str:
    """Point your endpoint at the version that champion names, and return a line about it.

    Args:
        model_name: your model's three-part name.
        endpoint: your endpoint's name.

    Returns:
        One line: the endpoint is changing to that version, already serves it, or is still busy.
    """
    from databricks.sdk import WorkspaceClient
    from databricks.sdk.service.serving import ServedEntityInput

    mlflow.set_registry_uri("databricks-uc")
    alias = str(mlflow.MlflowClient().get_model_version_by_alias(model_name, "champion").version)
    f = endpoint_facts(endpoint)
    if f is None:
        return f"champion names version {alias}. No endpoint named {endpoint}. Run cell 2 again."
    if f["update"] == "IN_PROGRESS":
        return f"champion names version {alias}. Your endpoint is still changing. Run this cell again later."
    if f["version"] == alias:
        return f"champion names version {alias}. Your endpoint already serves version {alias}."
    WorkspaceClient().serving_endpoints.update_config(name=endpoint, served_entities=[ServedEntityInput(
        entity_name=model_name, entity_version=alias, workload_size="Small", scale_to_zero_enabled=True)])
    return f"champion names version {alias}. Your endpoint is changing to version {alias}."
