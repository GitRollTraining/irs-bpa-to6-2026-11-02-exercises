"""The done check for exercise 2. Cell 4 of the notebook runs it. From the course folder:

    python week-05/day-03/exercise-02-score-on-the-case-page/check.py

reads your prediction from the saved notebook. It calls no endpoint: it gives get_score a stand-in
endpoint, in a Python process of its own, and opens the page of CS-2026-0002 with the workbench's
test client. A check of the real endpoint is your own look at the page in the browser (step 6).
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = HERE / "reference-app"
NOTEBOOK = HERE / "exercise.ipynb"
CASE = "CS-2026-0002"
STAND_IN_URL = "https://stand-in.invalid/serving-endpoints/stand-in/invocations"
STAND_IN_TOKEN = "stand-in-token-for-the-check"
STAND_IN_SCORE = "stand-in score"
BELOW = "# ===== Paste your get_score function below this line. ====="
ABOVE = "# ===== Paste your get_score function above this line. ====="
TEXT_FILES = {".py", ".html", ".json", ".md", ".ini", ".txt", ".cfg", ".toml", ".env", ""}


def pasted_part(app: Path = APP) -> str:
    """Return the text of scoring.py between the two marked lines ("" when a marked line is missing)."""
    text = (app / "scoring.py").read_text(encoding="utf-8")
    if BELOW not in text or ABOVE not in text:
        return ""
    return text.split(BELOW, 1)[1].split(ABOVE, 1)[0]


def token_findings(app: Path = APP) -> list[str]:
    """Return each file of the workbench that holds a token, or a line that writes one in the code."""
    patterns = [re.compile(r"dapi[0-9a-f]{16,}"), re.compile(r"Bearer [A-Za-z0-9._-]{16,}"),
                re.compile(r"""\btoken\s*=\s*['"][^'"]+['"]""", re.IGNORECASE)]
    start = os.environ.get("ENDPOINT_TOKEN", "")[:8]
    found = []
    for path in sorted(app.rglob("*")):
        if not path.is_file() or path.suffix not in TEXT_FILES or "__pycache__" in path.parts:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        if any(p.search(text) for p in patterns) or (len(start) == 8 and start in text):
            found.append(path.relative_to(app).as_posix())
    return found


def page_run(app: Path = APP) -> dict:
    """Open the page of CS-2026-0002 in a Python process of its own, with a stand-in endpoint.

    Returns:
        What the page shows as Selection score ("shown"), each call get_score made ("calls"),
        and any error the workbench raised ("error").
    """
    env = {**os.environ, "ENDPOINT_URL": STAND_IN_URL, "ENDPOINT_TOKEN": STAND_IN_TOKEN,
           "PYTHONDONTWRITEBYTECODE": "1"}
    run = subprocess.run([sys.executable, str(Path(__file__).resolve()), "--page"], cwd=app, env=env,
                         capture_output=True, text=True, timeout=120)
    lines = [line for line in run.stdout.splitlines() if line.startswith("{")]
    if not lines:
        return {"shown": None, "calls": [], "error": (run.stderr.strip() or "no output").splitlines()[-1]}
    return json.loads(lines[-1])


def page_mode() -> None:
    """Run inside the workbench's folder: replace requests.post with a stand-in, then open the page."""
    sys.path.insert(0, os.getcwd())
    calls = []
    try:
        import requests

        class Reply:
            def __init__(self, status: int, body: dict) -> None:
                self.status_code, self._body = status, body

            def json(self) -> dict:
                return self._body

        def stand_in_post(url: str, headers: dict | None = None, json: dict | None = None,  # noqa: A002
                          timeout: object = None, **_: object) -> Reply:
            calls.append({"url": url, "headers": headers or {}, "json": json, "timeout": timeout})
            if (headers or {}).get("Authorization") != f"Bearer {STAND_IN_TOKEN}":
                return Reply(401, {"error_code": "UNAUTHENTICATED"})
            return Reply(200, {"predictions": [STAND_IN_SCORE]})

        requests.post = stand_in_post
        import app as workbench
        import scoring
        page = workbench.app.test_client().get(f"/cases/{CASE}").get_data(as_text=True)
        match = re.search(r"<dt>Selection score</dt><dd>(.*?)</dd>", page)
        case = next(c for c in json_load(Path("data/cases.json")) if c["case_id"] == CASE)
        print(json.dumps({"shown": match.group(1) if match else None, "calls": calls, "error": None,
                          "columns": scoring.COLUMNS, "values": scoring.case_values(case)}))
    except Exception as error:  # report it as a line left, not a traceback
        print(json.dumps({"shown": None, "calls": calls, "error": f"{type(error).__name__}: {error}"}))


def json_load(path: Path) -> list:
    """Return the JSON in a file."""
    return json.loads(path.read_text(encoding="utf-8"))


def notebook_prediction(notebook: Path = NOTEBOOK) -> str:
    """Return the prediction typed in cell 3 of the saved notebook ("" when there is none)."""
    for cell in json_load(notebook)["cells"]:
        source = "".join(cell.get("source", ""))
        if cell.get("cell_type") == "code" and source.startswith("# 3."):
            match = re.search(r"""^prediction\s*=\s*(['"])(.*)\1""", source, re.MULTILINE)
            return match.group(2) if match else ""
    return ""


def left(prediction: str, app: Path = APP) -> list[str]:
    """Return what is left: one line for each thing that is not yet right."""
    out = []
    if "def get_score" not in pasted_part(app):
        out.append("No get_score between the two marked lines of scoring.py yet. Step 2.")
    else:
        run = page_run(app)
        call = run["calls"][0] if run["calls"] else None
        if run["error"]:
            out.append(f"The case page stopped with {run['error']}. Compare your get_score with "
                       "get_score_from_tuesday.py. Step 2.")
        elif call is None:
            out.append("The case page did not call get_score. Paste the whole function, from def to its last "
                       "return, between the two marked lines. Step 2.")
        elif call["json"] != {"dataframe_split": {"columns": run["columns"], "data": [run["values"]]}}:
            out.append("get_score did not send the case as one row of dataframe_split with COLUMNS. "
                       "Compare it with get_score_from_tuesday.py. Step 2.")
        elif call["headers"].get("Authorization") != f"Bearer {STAND_IN_TOKEN}" or call["url"] != STAND_IN_URL:
            out.append("get_score did not use the address and the token that scoring.py reads from "
                       "ENDPOINT_URL and ENDPOINT_TOKEN. Use the names ENDPOINT_URL and token in it. Step 2.")
        elif call["timeout"] is None:
            out.append("get_score sends with no timeout. Add timeout=TIMEOUT_SECONDS to requests.post. Step 2.")
        elif run["shown"] != STAND_IN_SCORE:
            out.append(f"The page shows {run['shown']} as Selection score, not what get_score returned. "
                       "Paste the function again from get_score_from_tuesday.py. Step 2.")
    found = token_findings(app)
    if found:
        out.append(f"A token is written in {', '.join(found)}. Remove it: the workbench reads the token from "
                   "ENDPOINT_TOKEN. Step 5.")
    if prediction.strip().lower().rstrip(".") != "no score now":
        out.append("Cell 3: no right prediction yet. Step 3.")
    return out


def report(prediction: str, app: Path = APP) -> str:
    """Return what the check prints: Done, or Not yet with each thing left."""
    out = left(prediction, app)
    if not out:
        return ("Done: get_score is in its place, the page of CS-2026-0002 shows what it returned, no file "
                "holds a token, and your prediction is right.")
    return "\n".join([f"Not yet: {len(out)} left."] + ["- " + item for item in out])


if __name__ == "__main__":
    if sys.argv[1:] == ["--page"]:
        page_mode()
    else:
        given = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE
        print(report(notebook_prediction(given / "exercise.ipynb"), given / "reference-app"))
