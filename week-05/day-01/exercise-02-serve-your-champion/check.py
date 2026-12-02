"""The done check for exercise 2. In Databricks, cell 5 of the notebook runs it: it reads your
endpoint from the workspace (its served model, version, size, scale to zero and state) and the version
the alias champion names, and compares them with the version you typed in cell 3. Without Databricks,
from the course folder:

    python3 week-05/day-01/exercise-02-serve-your-champion/check.py --start
    python3 week-05/day-01/exercise-02-serve-your-champion/check.py <facts.json>

reads the same facts from a JSON file (or the notebook's starting state). No model is called.
"""
import json
import sys
from pathlib import Path

START = {"model": "course.learner_NN.case_selection_model", "endpoint": "learner-NN-case-selection",
         "champion": "1", "typed": "", "found": None}


def left(f: dict) -> list[str]:
    """Return what is left: one line for each thing that is not yet right.

    Args:
        f: the facts: model (your model's full name), endpoint (the endpoint's name), champion (the
            version the alias champion names), typed (the version typed in cell 3) and found (the
            endpoint as the workspace holds it, or None: its entity, version, size, scale_to_zero,
            ready and update).

    Returns:
        One line per problem; an empty list when the exercise is done.
    """
    out = []
    if str(f["typed"]).strip() != str(f["champion"]):
        out.append("In cell 3, type the version number that cell 2 printed for champion. Step 2.")
    e = f["found"]
    if e is None:
        out.append(f"No endpoint named {f['endpoint']} yet. Create it on the Serving page. Step 3.")
        return out
    if e.get("entity") != f["model"] or str(e.get("version")) != str(f["champion"]):
        out.append(f"Your endpoint serves {e.get('entity')} version {e.get('version')}, not {f['model']} "
                   f"version {f['champion']}. See \"If a setting is wrong\".")
    if str(e.get("size")).lower() != "small" or e.get("scale_to_zero") is not True:
        out.append(f"Your endpoint is size {e.get('size')}, scale to zero {'on' if e.get('scale_to_zero') else 'off'}. "
                   "It must be Small, with scale to zero on. See \"If a setting is wrong\".")
    if e.get("update") == "UPDATE_FAILED":
        out.append("Your endpoint failed to start. Tell the trainer. See \"If your endpoint does not become ready\".")
    elif e.get("ready") != "READY":
        out.append("Your endpoint is not ready yet. Run cell 4 again in a few minutes, then this cell. Step 5. "
                   "After 15 minutes, see \"If your endpoint does not become ready\".")
    return out


def report(f: dict) -> str:
    """Return what the check cell prints: Done, or Not yet with each thing left."""
    out = left(f)
    if not out:
        return (f"Done: {f['endpoint']} serves {f['model']} version {f['champion']}, the version champion names, "
                "on a Small endpoint with scale to zero on, and it is ready.")
    return "\n".join([f"Not yet: {len(out)} left."] + ["- " + item for item in out])


def endpoint_facts(name: str) -> dict | None:
    """The endpoint as the workspace holds it, or None when there is no endpoint of that name."""
    from databricks.sdk import WorkspaceClient
    from databricks.sdk.errors import NotFound

    try:
        e = WorkspaceClient().serving_endpoints.get(name)
    except NotFound:
        return None
    served = (e.config.served_entities if e.config and e.config.served_entities else None) or \
             (e.pending_config.served_entities if e.pending_config and e.pending_config.served_entities else [])
    first = served[0] if served else None
    ready = e.state.ready.value if e.state and e.state.ready else None
    update = e.state.config_update.value if e.state and e.state.config_update else None
    return {"entity": getattr(first, "entity_name", None), "version": getattr(first, "entity_version", None),
            "size": getattr(first, "workload_size", None), "scale_to_zero": getattr(first, "scale_to_zero_enabled", None),
            "ready": ready, "update": update}


def in_notebook(g: dict) -> str:
    """Return what the check cell prints, from the notebook's values (cell 5 passes them)."""
    given = g["given"]
    facts = {"model": given["model"], "endpoint": given["endpoint"], "champion": given["champion"],
             "typed": g.get("version_to_serve", ""), "found": endpoint_facts(given["endpoint"])}
    return report(facts)


if __name__ == "__main__":
    given = START if sys.argv[1:] == ["--start"] else json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(report(given))
