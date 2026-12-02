"""The done check for exercise 3. Cell 5 of the notebook runs it. From the course folder:

    python week-05/day-03/exercise-03-explain-the-score/check.py

reads your prediction from the saved notebook. It calls no endpoint: it opens the page of
CS-2026-0002 with the workbench's test client twice, in Python processes of its own, with a stand-in
endpoint that first accepts the call and then refuses it. Your own look at the page in the browser
(steps 3 and 6) is the check of the real endpoint.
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
NOTE = HERE / "why-it-scored.md"
CASE = "CS-2026-0002"
STAND_IN_URL = "https://stand-in.invalid/serving-endpoints/stand-in/invocations"
STAND_IN_TOKEN = "stand-in-token-for-the-check"
WRONG_TOKEN = "a-wrong-token-for-the-check"
STAND_IN_SCORE = "stand-in score"
# Words that name each feature in a sentence, from its plain name on the page.
WORDS = {
    "filing_status": ["filing status"], "wages_amt": ["wage"], "taxable_interest_amt": ["interest"],
    "other_income_amt": ["other income"], "total_income": ["total income"],
    "agi_amt": ["adjusted gross income", "agi"], "deduction_amt": ["deduction"],
    "total_tax_amt": ["tax"], "withholding_amt": ["withh"], "tax_to_agi": ["tax"],
    "deduction_to_agi": ["deduction"], "deduction_missing": ["empty", "missing"],
}
DIRECTION = re.compile(r"\b(up|down|upward|downward|rais\w*|lower\w*|increas\w*|decreas\w*|higher|above|below)\b",
                       re.IGNORECASE)
CLAIMS = re.compile(r"\bcaus\w*|would change|will change|\bproves?\b", re.IGNORECASE)


def page_run(token: str, app: Path = APP) -> dict:
    """Open the page of CS-2026-0002 in a Python process of its own, with a stand-in endpoint.

    Args:
        token: The token the workbench reads from ENDPOINT_TOKEN; the stand-in accepts only its own.
        app: The workbench's folder.

    Returns:
        What the page shows as Selection score ("shown"), each feature line under "Why this score"
        ("features"), the three features explain.top_pushes returns ("top"), and any error ("error").
    """
    env = {**os.environ, "ENDPOINT_URL": STAND_IN_URL, "ENDPOINT_TOKEN": token, "PYTHONDONTWRITEBYTECODE": "1"}
    run = subprocess.run([sys.executable, str(Path(__file__).resolve()), "--page"], cwd=app, env=env,
                         capture_output=True, text=True, timeout=120)
    lines = [line for line in run.stdout.splitlines() if line.startswith("{")]
    if not lines:
        return {"shown": None, "features": [], "top": [], "error": (run.stderr.strip() or "no output").splitlines()[-1]}
    return json.loads(lines[-1])


def page_mode() -> None:
    """Run inside the workbench's folder: replace requests.post with a stand-in, then open the page."""
    sys.path.insert(0, os.getcwd())
    try:
        import requests

        class Reply:
            def __init__(self, status: int, body: dict) -> None:
                self.status_code, self._body = status, body

            def json(self) -> dict:
                return self._body

        def stand_in_post(url: str, headers: dict | None = None, **_: object) -> Reply:
            if (headers or {}).get("Authorization") != f"Bearer {STAND_IN_TOKEN}":
                return Reply(401, {"error_code": "UNAUTHENTICATED"})
            return Reply(200, {"predictions": [STAND_IN_SCORE]})

        requests.post = stand_in_post
        import app as workbench
        import explain
        page = workbench.app.test_client().get(f"/cases/{CASE}").get_data(as_text=True)
        shown = re.search(r"<dt>Selection score</dt><dd>(.*?)</dd>", page)
        features = re.findall(r"<li>(.*?): pushed the score (up|down)</li>", page) if "Why this score" in page else []
        top = [name for name, _ in sorted(json.loads(explain.PUSHES_FILE.read_text(encoding="utf-8"))["cases"][CASE].items(),
                                          key=lambda item: abs(item[1]), reverse=True)[:3]]
        print(json.dumps({"shown": shown.group(1) if shown else None, "features": features, "top": top,
                          "error": None}))
    except Exception as error:  # report it as a line left, not a traceback
        print(json.dumps({"shown": None, "features": [], "top": [], "error": f"{type(error).__name__}: {error}"}))


def note_problems(top: list[str], note: Path = NOTE) -> list[str]:
    """Return what is wrong with the two sentences in why-it-scored.md (an empty list when they are right)."""
    text = note.read_text(encoding="utf-8") if note.exists() else ""
    text = re.sub(r"<!--.*?-->", " ", text, flags=re.DOTALL)
    text = " ".join(line for line in text.splitlines() if not line.lstrip().startswith("#")).strip()
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", text) if len(s.split()) >= 3]
    if len(sentences) < 2:
        return ["why-it-scored.md: write two sentences under the comment line. Step 4."]
    out = []
    named = [name for name in top if any(word in text.lower() for word in WORDS[name])]
    if len(named) < 2:
        out.append("why-it-scored.md: name at least two of the three features that the page shows, in their "
                   "plain words. Step 4.")
    if not DIRECTION.search(text):
        out.append("why-it-scored.md: say which way each feature pushed the score, up or down. Step 4.")
    if CLAIMS.search(text):
        out.append("why-it-scored.md: do not say that a feature caused the score, or that a change to it would "
                   "change the outcome. Step 4.")
    return out


def notebook_prediction(notebook: Path) -> str:
    """Return the prediction typed in cell 4 of the saved notebook ("" when there is none)."""
    for cell in json.loads(notebook.read_text(encoding="utf-8"))["cells"]:
        source = "".join(cell.get("source", ""))
        if cell.get("cell_type") == "code" and source.startswith("# 4."):
            match = re.search(r"""^prediction\s*=\s*(['"])(.*)\1""", source, re.MULTILINE)
            return match.group(2) if match else ""
    return ""


def left(prediction: str, app: Path = APP, note: Path = NOTE) -> list[str]:
    """Return what is left: one line for each thing that is not yet right."""
    out = []
    right = page_run(STAND_IN_TOKEN, app)
    wrong = page_run(WRONG_TOKEN, app)
    if right["error"] or wrong["error"]:
        out.append(f"The case page stopped with {right['error'] or wrong['error']}. Run the reset (Start from), "
                   "then do step 2 again.")
        return out
    if right["shown"] != STAND_IN_SCORE:
        out.append(f"The page shows {right['shown']} as Selection score, not what get_score returned. Run the "
                   "reset (Start from), then do step 2 again.")
    elif len(right["features"]) != 3:
        out.append("No explanation on the page yet. Step 2.")
    if wrong["shown"] != "no score now" or wrong["features"]:
        out.append("With a refused call, the page must show no score now and no explanation. Run the reset "
                   "(Start from), then do step 2 again.")
    out += note_problems(right["top"], note)
    if prediction.strip().lower().rstrip(".") != "no score now":
        out.append("Cell 4: no right prediction yet. Step 5.")
    return out


def report(prediction: str, app: Path = APP, note: Path = NOTE) -> str:
    """Return what the check prints: Done, or Not yet with each thing left."""
    out = left(prediction, app, note)
    if not out:
        return ("Done: the page of CS-2026-0002 shows three features beside the score, and no score now with "
                "no features. Your two sentences and your prediction are right.")
    return "\n".join([f"Not yet: {len(out)} left."] + ["- " + item for item in out])


if __name__ == "__main__":
    if sys.argv[1:] == ["--page"]:
        page_mode()
    else:
        given = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE
        print(report(notebook_prediction(given / "exercise.ipynb"), given / "reference-app", given / "why-it-scored.md"))
