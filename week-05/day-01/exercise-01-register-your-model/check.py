"""The done check for exercise 1. In Databricks, cell 6 of the notebook runs it: it reads from the
registry which version the alias champion names on your model and which run made that version, and
compares them with the run cell 2 gave you and the names you typed in cells 3 and 5. Without
Databricks, from the course folder:

    python3 week-05/day-01/exercise-01-register-your-model/check.py --start
    python3 week-05/day-01/exercise-01-register-your-model/check.py <facts.json>

reads the same facts from a JSON file (or the notebook's starting state). No model is called.
"""
import json
import sys
from pathlib import Path

START = {"model": "course.learner_NN.case_selection_model", "run_id": "<the run cell 2 made>",
         "typed_run": "", "typed_model": "", "i_expect": "", "champion": None,
         "what_changes": "", "what_stays": ""}


def left(f: dict) -> list[str]:
    """Return what is left: one line for each thing that is not yet right.

    Args:
        f: the facts: model (your model's name), run_id (the run cell 2 made), typed_run, typed_model
            and i_expect (typed in cell 3), champion (the version the alias champion names, as the
            registry holds it, with the run that made it, or None), what_changes and what_stays (cell 5).

    Returns:
        One line per problem; an empty list when the exercise is done.
    """
    out = []
    if str(f["typed_run"]).strip() != f["run_id"]:
        out.append("In cell 3, type the run ID that cell 2 printed. Step 2.")
    if str(f["typed_model"]).strip() != f["model"]:
        out.append(f"In cell 3, type your model's name, {f['model']}. Step 2.")
    if not str(f["i_expect"]).strip():
        out.append("In cell 3, type the version number that you expect. Step 2.")
    c = f["champion"]
    if c is None:
        out.append("No version of your model has the alias champion yet. Step 4.")
    elif c["run_id"] != f["run_id"]:
        out.append(f"champion names version {c['version']}, which another run made. In cell 4, type the "
                   "version number that cell 3 printed, then run cells 4 and 6 again. Step 4.")
    if not str(f["what_changes"]).strip() or not str(f["what_stays"]).strip():
        out.append("In cell 5, write both sentences. Step 5.")
    return out


def report(f: dict) -> str:
    """Return what the check cell prints: Done, or Not yet with each thing left."""
    out = left(f)
    if not out:
        return (f"Done: {f['model']} version {f['champion']['version']} comes from your run, "
                "and the alias champion names it.")
    return "\n".join([f"Not yet: {len(out)} left."] + ["- " + item for item in out])


def champion_facts(model: str) -> dict | None:
    """The version champion names on the model, and the run that made it, or None."""
    import mlflow
    from mlflow.exceptions import MlflowException

    mlflow.set_registry_uri("databricks-uc")
    try:
        v = mlflow.MlflowClient().get_model_version_by_alias(model, "champion")
    except MlflowException:
        return None
    return {"version": str(v.version), "run_id": v.run_id}


def in_notebook(g: dict) -> str:
    """Return what the check cell prints, from the notebook's values (cell 6 passes them)."""
    given = g["given"]
    facts = {"model": given["model"], "run_id": given["run_id"], "typed_run": g.get("run_id", ""),
             "typed_model": g.get("model_name", ""), "i_expect": g.get("i_expect", ""),
             "champion": champion_facts(given["model"]),
             "what_changes": g.get("what_changes", ""), "what_stays": g.get("what_stays", "")}
    return report(facts)


if __name__ == "__main__":
    given = START if sys.argv[1:] == ["--start"] else json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(report(given))
