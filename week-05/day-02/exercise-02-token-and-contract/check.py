"""The done check for exercise 2, and two helpers its cells use. In Databricks, cell 4 counts the
cells of this notebook that hold the token (`token_cells`), cell 6 runs the given test (`run_test`),
and cell 7 checks the notebook's values (`in_notebook`). Without Databricks, from the course folder:

    python3 week-05/day-02/exercise-02-token-and-contract/check.py --start
    python3 week-05/day-02/exercise-02-token-and-contract/check.py <facts.json>

reads the same facts from a JSON file (or the notebook's starting state). No model is called.
"""
import base64
import json
import sys
import traceback
from pathlib import Path

SCOPE, KEY = "course-week-05", "endpoint-token"  # the names in cell 1's token line
HERE = Path(__file__).resolve().parent
START = {"status": None, "scope_typed": "", "key_typed": "", "token_cells": None, "contract": "",
         "test": None, "columns": json.loads((HERE / "request.json").read_text(encoding="utf-8"))["dataframe_split"]["columns"]}


def contract_left(text: str, columns: list[str]) -> list[str]:
    """Return what the contract in cell 5 does not yet say: each field missing, and each part missing."""
    out = []
    missing = [c for c in columns if c not in text]
    if missing:
        out.append(f"Your contract does not name {len(missing)} of the fields in, such as {missing[0]}. "
                   "Name each one, from signature.json. Step 5.")
    low = text.lower()
    if "required" not in low:
        out.append("Your contract does not say which fields are required. Step 5.")
    if "200" not in text:
        out.append("Your contract does not name the status code that comes back on success. Step 5.")
    if "predictions" not in low and "score" not in low:
        out.append("Your contract does not say where the score is in the body. Step 5.")
    return out


def left(f: dict) -> list[str]:
    """Return what is left: one line for each thing that is not yet right.

    Args:
        f: the facts: status (cell 2's status code, or None), scope_typed and key_typed (cell 3),
            token_cells (cell 4's count, or None), contract (cell 5's text), test ("passed",
            "failed" or None, from cell 6) and columns (the fields of request.json).

    Returns:
        One line per problem; an empty list when the exercise is done.
    """
    out = []
    if f["status"] != 200:
        out.append("Run cells 1 and 2: cell 2's call must come back with status code 200. Step 2.")
    if f["scope_typed"].strip() != SCOPE or f["key_typed"].strip() != KEY:
        out.append("In cell 3, type the scope's name and the key's name from cell 1's token line. Step 3.")
    if f["token_cells"] is None:
        out.append("Run cell 4: it searches this notebook for the token. Step 4.")
    elif f["token_cells"] > 0:
        out.append(f"The token is in {f['token_cells']} cells. Delete it from each, then run cell 4 again. Step 4.")
    if not f["contract"].strip():
        out.append("In cell 5, write your contract between the triple quotes. Step 5.")
    else:
        out.extend(contract_left(f["contract"], f["columns"]))
    if f["test"] != "passed":
        out.append("Run cell 6 after cell 2: the given test must pass. Step 6.")
    return out


def report(f: dict) -> str:
    """Return what the check cell prints: Done, or Not yet with each thing left."""
    out = left(f)
    if not out:
        return ("Done: the token is read from a secret and is in no cell, your contract names the fields in, "
                "which are required, and what comes back, and the test of it passed.")
    return "\n".join([f"Not yet: {len(out)} left."] + ["- " + item for item in out])


def run_test(test, r) -> str:
    """Run one test function, print whether it passed, and on a failure the assert and the response.

    Args:
        test: the test function, such as test_score_contract.
        r: the response the test reads, shown when the test fails.

    Returns:
        "passed" or "failed".
    """
    try:
        test()
    except AssertionError:
        line = traceback.extract_tb(sys.exc_info()[2])[-1].line
        try:
            body = r.json()
        except ValueError:
            body = r.text
        print(f"The test failed at: {line}\nThe response: status code {r.status_code}, body {body}")
        return "failed"
    print("The test passed.")
    return "passed"


def notebook_text() -> str:
    """Return this notebook's text as the workspace has it saved (Databricks only)."""
    from databricks.sdk import WorkspaceClient
    from databricks.sdk.service.workspace import ExportFormat
    from databricks.sdk.runtime import dbutils

    path = dbutils.notebook.entry_point.getDbutils().notebook().getContext().notebookPath().get()
    exported = WorkspaceClient().workspace.export(path, format=ExportFormat.SOURCE)
    return base64.b64decode(exported.content).decode("utf-8")


def token_cells(token: str, g: dict | None = None, text: str | None = None) -> int:
    """Return how many cells of the notebook hold the token itself.

    Args:
        token: the token cell 1 read from the secret.
        g: the notebook's values (unused; kept so that the cell reads the same in each place).
        text: the notebook's text; read from the workspace when None.
    """
    text = notebook_text() if text is None else text
    if text.lstrip().startswith("{"):  # a saved .ipynb file
        cells = ["".join(c["source"]) for c in json.loads(text)["cells"]]
    else:  # Databricks' source form: cells are separated by "# COMMAND ----------"
        cells = text.split("# COMMAND ----------")
    return sum(token in c for c in cells)


def in_notebook(g: dict) -> str:
    """Return what the check cell prints, from the notebook's values (cell 7 passes them)."""
    r = g.get("r")
    return report({"status": getattr(r, "status_code", None), "scope_typed": g.get("scope_name", ""),
                   "key_typed": g.get("key_name", ""), "token_cells": g.get("token_cells"),
                   "contract": g.get("contract", ""), "test": g.get("test_result"), "columns": g.get("COLUMNS", START["columns"])})


if __name__ == "__main__":
    facts = START if sys.argv[1:] == ["--start"] else json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(report(facts))
