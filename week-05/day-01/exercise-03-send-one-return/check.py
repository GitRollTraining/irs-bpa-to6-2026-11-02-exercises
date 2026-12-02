"""The done check for exercise 3. In Databricks, cell 3 of the notebook runs it: it sends the given body,
request.json, to the endpoint you named in cell 2, once, and compares the score with your first score;
then it reads the rest of cell 2. Without Databricks, from the course folder:

    python3 week-05/day-01/exercise-03-send-one-return/check.py --start
    python3 week-05/day-01/exercise-03-send-one-return/check.py <facts.json>

reads the same facts from a JSON file (or the notebook's starting state). No endpoint is called.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
COLUMNS = json.loads((HERE / "request.json").read_text(encoding="utf-8"))["dataframe_split"]["columns"]
START = {"endpoint_name": "", "first_score": "", "changed_field": "", "second_score": "", "i_expect": "",
         "removed_field": "", "message": "", "endpoint_score": None}


def plain(value: object) -> str:
    """Return a score as plain text: no brackets, quotes or spaces around it, in lower case."""
    return str(value).strip().strip("[]").strip().strip("'\"").strip().lower()


def left(f: dict) -> list[str]:
    """Return what is left: one line for each thing that is not yet right.

    Args:
        f: the values typed in cell 2 (endpoint_name, first_score, changed_field, second_score, i_expect,
            removed_field, message) and endpoint_score: the score the endpoint gives for request.json,
            or None when it could not be asked, or a text that starts with "error:".

    Returns:
        One line per problem; an empty list when the exercise is done.
    """
    out = []
    got = f["endpoint_score"]
    if not str(f["endpoint_name"]).strip():
        out.append("In cell 2, type the name of the endpoint you sent to. Step 1.")
    elif got is None or str(got).startswith("error:"):
        out.append(f"Cell 3 could not ask {f['endpoint_name']} ({got or 'no answer'}). "
                   "See \"If the endpoint does not answer\".")
    elif plain(f["first_score"]) != plain(got):
        out.append(f"Your first score is \"{f['first_score']}\", but the endpoint gives \"{plain(got)}\" for the "
                   "given body. Type the value under predictions. Step 1.")
    if f["changed_field"].strip() not in COLUMNS or not plain(f["second_score"]):
        out.append("In cell 2, type the field you changed, as columns names it, and the score after it. Step 2.")
    if not str(f["i_expect"]).strip():
        out.append("In cell 2, type what you expected before you sent the request with a field missing. Step 3.")
    if f["removed_field"].strip() not in COLUMNS:
        out.append("In cell 2, type the field you deleted, as columns names it. Step 4.")
    if not str(f["message"]).strip() or "predictions" in str(f["message"]):
        out.append("In cell 2, copy the message the endpoint gave for the request with a field missing. Step 4.")
    return out


def report(f: dict) -> str:
    """Return what the check cell prints: Done, or Not yet with each thing left."""
    out = left(f)
    if not out:
        return (f"Done: {f['endpoint_name']} gives {plain(f['first_score'])} for the given return, "
                f"{plain(f['second_score'])} after {f['changed_field']} changed, and a message without {f['removed_field']}.")
    return "\n".join([f"Not yet: {len(out)} left."] + ["- " + item for item in out])


def endpoint_score(name: str) -> str | None:
    """Send request.json to the endpoint once; return its first prediction, or "error: ..."."""
    from databricks.sdk import WorkspaceClient
    from databricks.sdk.service.serving import DataframeSplitInput

    split = json.loads((HERE / "request.json").read_text(encoding="utf-8"))["dataframe_split"]
    try:
        r = WorkspaceClient().serving_endpoints.query(
            name=name, dataframe_split=DataframeSplitInput(columns=split["columns"], data=split["data"]))
    except Exception as e:  # a missing endpoint, a permission, or an endpoint still starting
        return f"error: {str(e).splitlines()[0][:120]}"
    return str(r.predictions[0]) if r.predictions else None


def in_notebook(g: dict) -> str:
    """Return what the check cell prints, from the notebook's values (cell 3 passes them)."""
    facts = {k: str(g.get(k, "")) for k in START if k != "endpoint_score"}
    facts["endpoint_score"] = endpoint_score(facts["endpoint_name"].strip()) if facts["endpoint_name"].strip() else None
    return report(facts)


if __name__ == "__main__":
    given = START if sys.argv[1:] == ["--start"] else json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(report(given))
