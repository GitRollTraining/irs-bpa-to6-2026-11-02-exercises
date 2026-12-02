"""The done check for exercise 1. In Databricks, cell 4 of the notebook runs it on the notebook's
values: the endpoint's name in cell 1, the response `r` of cell 2's call, and the sentence in cell 3.
Without Databricks, from the course folder:

    python3 week-05/day-02/exercise-01-call-from-python/check.py --start
    python3 week-05/day-02/exercise-01-call-from-python/check.py <facts.json>

reads the same facts from a JSON file (or the notebook's starting state). No model is called.
"""
import json
import sys
from pathlib import Path

START = {"endpoint": "learner-NN-case-selection", "status": None, "body": None, "why": ""}


def left(f: dict) -> list[str]:
    """Return what is left: one line for each thing that is not yet right.

    Args:
        f: the facts: endpoint (the name in cell 1), status (the status code of cell 2's call, or
            None), body (the decoded body of a 200 response, or None) and why (cell 3's sentence).

    Returns:
        One line per problem; an empty list when the exercise is done.
    """
    out = []
    if f["endpoint"] in ("", "learner-NN-case-selection"):
        out.append("In cell 1, type your endpoint's name, then run cells 1 and 2. Step 1.")
    if f["status"] is None:
        out.append("Run cell 2: it sends the return to your endpoint. Step 2.")
    elif f["status"] != 200:
        out.append(f"Cell 2's call came back with status code {f['status']}, not 200. "
                   "See \"If cell 2 does not print 200\".")
    elif not isinstance(f["body"], dict) or "predictions" not in f["body"]:
        out.append("Cell 2's response has no score under predictions. Run cell 2 again; then tell the trainer.")
    if not str(f["why"]).strip():
        out.append("In cell 3, write your sentence between the quotes, then run cell 3. Step 3.")
    return out


def report(f: dict) -> str:
    """Return what the check cell prints: Done, or Not yet with each thing left."""
    out = left(f)
    if not out:
        return (f"Done: your call to {f['endpoint']} came back with status code 200, and its score is "
                f"{f['body']['predictions'][0]!r}.")
    return "\n".join([f"Not yet: {len(out)} left."] + ["- " + item for item in out])


def in_notebook(g: dict) -> str:
    """Return what the check cell prints, from the notebook's values (cell 4 passes them)."""
    r = g.get("r")
    status = getattr(r, "status_code", None)
    body = None
    if status == 200:
        try:
            body = r.json()
        except ValueError:
            body = None
    return report({"endpoint": g.get("endpoint_name", ""), "status": status, "body": body,
                   "why": g.get("why_status_first", "")})


if __name__ == "__main__":
    facts = START if sys.argv[1:] == ["--start"] else json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(report(facts))
