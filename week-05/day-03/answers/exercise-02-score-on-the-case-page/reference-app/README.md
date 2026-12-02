# Case workbench: the reference application

A simulated compliance case-selection workbench. A reviewer sees a list of tax compliance cases, ranked by a selection score, and opens one to see its details. This is week 5 day 3's copy: each case page asks the served model for the case's score.

Every business, case number and amount in it is fictional.

## What is in it

| Path | What it holds |
|---|---|
| `app.py` | The Flask app: the case list at `/` and a page per case at `/cases/<case_id>` |
| `cases.py` | Loads the cases and computes the values the pages show: balance due, days open, the fixed rule's selection score |
| `scoring.py` | Asks the served model for a case's score; it reads the environment variables `ENDPOINT_URL` and `ENDPOINT_TOKEN`, and has a marked place for `get_score` |
| `explain.py` | Returns the three features that moved a case's score most, from `data/pushes.json` |
| `data/cases.json` | The fictional cases, each with the model's twelve input fields under `features` |
| `data/pushes.json` | Made-up pushes for each case, in the form of week 4's |
| `templates/` | The HTML pages: `base.html`, `list.html`, `case.html` |
| `tests/test_cases.py` | Unit tests of `cases.py` |
| `tests/e2e/` | End-to-end tests, added later in the course |

The case list still shows the fixed rule's selection score, which runs from 0 to 100 and adds three factors: 1 point per $1,000 of balance due (up to 40), 1 point per 10 days open (up to 30), and 10 points per missed filing (up to 30). A case page shows the score that the served model returned instead.

## Run it

Uses the course's shared uv environment. From the course folder (containing `pyproject.toml`), run:

```sh
uv sync
source .venv/bin/activate
cd week-05/day-03/answers/exercise-02-score-on-the-case-page/reference-app
export ENDPOINT_URL="<your endpoint's address>"
read -rs ENDPOINT_TOKEN
export ENDPOINT_TOKEN
flask --app app run
```

Open http://127.0.0.1:5000 in a browser. Stop the app with Ctrl+C.

## Run its tests

With the course folder's `.venv` active, from this app folder:

```sh
pytest
```
