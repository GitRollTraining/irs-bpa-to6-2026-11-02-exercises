"""The done check for exercise 1. In Databricks, cell 7 of the notebook runs it: it reads your model's
versions, the version champion names, the description of the new version and your endpoint from the
workspace, and the version you typed in cell 5. Without Databricks, from the course folder:

    python3 week-05/day-03/exercise-01-promote-and-roll-back/check.py --start
    python3 week-05/day-03/exercise-01-promote-and-roll-back/check.py <facts.json>

reads the same facts from a JSON file (or the notebook's starting state). No model is called.
"""
import json
import re
import sys
from pathlib import Path

START = {"model": "course.learner_NN.case_selection_model", "endpoint": "learner-NN-case-selection",
         "last_good": "1", "new": None, "champion": "1", "description": None, "i_expect": "",
         "found": {"version": "1", "pending": None, "ready": "READY", "update": "NOT_UPDATING"}}


def reason_left(text: str | None, last_good: str) -> list[str]:
    """Return what the reason on the new version still lacks.

    Args:
        text: the new version's description, or None.
        last_good: the version back in use.

    Returns:
        One line per part the reason lacks; an empty list when it names both.
    """
    if not (text or "").strip():
        return ["Version 2 has no reason yet. Step 5."]
    out = []
    if not re.search(rf"\b(version|v)\s*{last_good}\b", text, re.IGNORECASE):
        out.append(f"The reason does not say which version is back in use: version {last_good}. Step 5.")
    if "deduction" not in text.lower():
        out.append("The reason does not say what the message in missed-cases.md saw: which returns the new version missed. Step 5.")
    return out


def left(f: dict) -> list[str]:
    """Return what is left: one line for each thing that is not yet right.

    Args:
        f: the facts: model, endpoint, last_good (the version to roll back to), new (the retrained model's
            version, or None), champion (the version champion names), description (the new version's
            description), i_expect (the version typed in cell 5) and found (the endpoint, or None).

    Returns:
        One line per problem; an empty list when the exercise is done.
    """
    out = []
    if str(f["i_expect"]).strip() != str(f["last_good"]):
        out.append("In cell 5, type the version that your endpoint serves right after cell 4. Step 3.")
    if f["new"] is None:
        out.append("The retrained model is not registered yet. Run cell 3. Step 2.")
        return out
    if str(f["champion"]) != str(f["last_good"]):
        out.append(f"champion names version {f['champion']}, not version {f['last_good']}. Run cell 6. Step 4.")
    e = f["found"]
    if e is None:
        out.append(f"No endpoint named {f['endpoint']}. Run cell 2 again, then tell the trainer.")
    elif e.get("update") == "IN_PROGRESS" and str(e.get("pending")) == str(f["last_good"]):
        out.append(f"Your endpoint is changing to version {f['last_good']}. Run this cell later.")
    elif e.get("update") == "IN_PROGRESS":
        out.append(f"Your endpoint is still changing. Run cell 6 later. Step 4.")
    elif e.get("update") == "UPDATE_FAILED":
        out.append("Your endpoint's last change failed. Tell the trainer.")
    elif str(e.get("version")) != str(f["last_good"]):
        out.append(f"Your endpoint serves version {e.get('version')}, not version {f['last_good']}. "
                   "Run cell 6 again. Step 4.")
    elif e.get("ready") != "READY":
        out.append("Your endpoint is not ready yet. Run cell 5 in a few minutes, then this cell.")
    out += reason_left(f["description"], str(f["last_good"]))
    return out


def report(f: dict) -> str:
    """Return what the check cell prints: Done, or Not yet with each thing left."""
    out = left(f)
    if not out:
        return (f"Done: champion names version {f['last_good']}, version {f['new']} holds your reason, "
                f"and your endpoint serves version {f['last_good']}.")
    return "\n".join([f"Not yet: {len(out)} left."] + ["- " + item for item in out])


def in_notebook(g: dict) -> str:
    """Return what the check cell prints, from the notebook's values and the workspace (cell 7 passes them)."""
    import mlflow
    import promote
    import supply

    given = g["given"]
    mlflow.set_registry_uri("databricks-uc")
    client = mlflow.MlflowClient()
    model = given["model"]
    new = [v for v in client.search_model_versions(f"name='{model}'") if v.run_id == given["run_id"]]
    facts = {"model": model, "endpoint": given["endpoint"], "last_good": given["last_good"],
             "new": str(new[0].version) if new else None,
             "champion": supply.champion_version(client, model),
             "description": client.get_model_version(model, new[0].version).description if new else None,
             "i_expect": g.get("i_expect", ""), "found": promote.endpoint_facts(given["endpoint"])}
    return report(facts)


if __name__ == "__main__":
    given = START if sys.argv[1:] == ["--start"] else json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(report(given))
