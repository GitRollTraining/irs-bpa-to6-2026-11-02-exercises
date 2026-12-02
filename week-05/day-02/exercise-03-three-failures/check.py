"""The done check for exercise 3. In Databricks, cell 9 of the notebook runs it on the notebook's
values: what get_score returned for each call (`results`), the status codes cells 4 and 5 saw (`seen`),
the codes typed in cell 8, and the prediction in cell 6. Without Databricks, from the course folder:

    python3 week-05/day-02/exercise-03-three-failures/check.py --start
    python3 week-05/day-02/exercise-03-three-failures/check.py <facts.json>

reads the same facts from a JSON file (or the notebook's starting state). No model is called.
"""
import json
import sys
from pathlib import Path

NO_SCORE = "no score now"
START = {"results": {}, "seen": {}, "refused_code": "", "bad_request_code": "", "prediction": ""}


def left(f: dict) -> list[str]:
    """Return what is left: one line for each thing that is not yet right.

    Args:
        f: the facts: results (get_score's answer for "answered", "refused", "bad request" and
            "no answer in time"), seen (the status codes of the refused and the bad request),
            refused_code and bad_request_code (typed in cell 8) and prediction (cell 6).

    Returns:
        One line per problem; an empty list when the exercise is done.
    """
    out, res, seen = [], f["results"], f["seen"]
    if "answered" not in res:
        out.append("Run cells 1, 2 and 3: cell 3's call must get a score. Step 2.")
    elif res["answered"] == NO_SCORE:
        out.append("Cell 3 got no score now: the call that should work failed. Check cell 1's name, run cells 1 to 3 again.")
    for name, cell, step in (("refused", 4, 3), ("bad request", 5, 4), ("no answer in time", 7, 5)):
        if res.get(name) != NO_SCORE:
            out.append(f"Run cell {cell}: get_score must answer no score now for the {name}. Step {step}.")
    if not str(f["prediction"]).strip():
        out.append("In cell 6, write your prediction between the quotes. Step 5.")
    refused, bad = seen.get("refused"), seen.get("bad request")
    if refused is not None and str(f["refused_code"]).strip() != str(refused):
        out.append(f"In cell 8, type the status code that cell 4 printed. Step 6.")
    elif refused is not None and refused not in (401, 403):
        out.append(f"Cell 4 saw {refused}, not 401 or 403. Tell the trainer.")
    if bad is not None and str(f["bad_request_code"]).strip() != str(bad):
        out.append(f"In cell 8, type the status code that cell 5 printed. Step 6.")
    elif bad is not None and not 400 <= bad < 500:
        out.append(f"Cell 5 saw {bad}, which does not start with 4. Tell the trainer.")
    return out


def report(f: dict) -> str:
    """Return what the check cell prints: Done, or Not yet with each thing left."""
    out = left(f)
    if not out:
        return (f"Done: one call got a score; the refused call ({f['seen']['refused']}), the bad request "
                f"({f['seen']['bad request']}) and the call with no answer in time each got no score now, "
                "and the code went on.")
    return "\n".join([f"Not yet: {len(out)} left."] + ["- " + item for item in out])


def in_notebook(g: dict) -> str:
    """Return what the check cell prints, from the notebook's values (cell 9 passes them)."""
    return report({"results": g.get("results", {}), "seen": g.get("seen", {}),
                   "refused_code": g.get("refused_code", ""), "bad_request_code": g.get("bad_request_code", ""),
                   "prediction": g.get("prediction", "")})


if __name__ == "__main__":
    facts = START if sys.argv[1:] == ["--start"] else json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(report(facts))
