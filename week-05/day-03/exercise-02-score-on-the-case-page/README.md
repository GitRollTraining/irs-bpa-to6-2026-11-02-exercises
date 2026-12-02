# Exercise 2: Put your `get_score` function in the case workbench and open a case page that shows the served score (we do)

**Goal:** After this exercise, you can make the case workbench ask your endpoint for a case's score, with no token in its code.

**Scenario:** An examiner opens the page of case CS-2026-0002 and never sees a notebook. You put Tuesday's function in the workbench.

**(we do):** you repeat the trainer's steps on your own copy.

**Where you work:** on your Workstation, not in Databricks. The workbench there calls your endpoint in Databricks. Folder: `week-05/day-03/exercise-02-score-on-the-case-page`, with this notebook, two terminals and the browser.

**Cells:** "cell N" is the code cell whose first line is `# N.`. A `%cd` line moves a cell into this folder.

**Done when:** cell 4, the check, prints `Done:`. In your browser, the page of CS-2026-0002 shows your endpoint's value as Selection score.

**Optional part:** Finished early? Compare the value of a second case's page with CS-2026-0002's.

**What you need to know first:** an environment variable is a named value that you set in a terminal. A program started there reads it.

**What you have:**

- `reference-app`: a copy of the case workbench, a Flask app, with made-up cases.
- `reference-app/scoring.py`: it reads the two variables. It has a marked place for `get_score`.
- `get_score_from_tuesday.py`: a copy of Tuesday's `get_score`, supplied here.
- From the trainer: the address and the class's token.
- Your endpoint, `learner-NN-case-selection`, with your two-digit learner number, such as `07`. It serves your model from Unity Catalog. If it does not answer, use the name of the spare endpoint, which the trainer started.

**Start from:** `exercise-02-score-on-the-case-page` as the course gives it, at step 1. To start again, run `python3 reset.py exercise-02-score-on-the-case-page` in the course folder.

### Step 1. See the start

1. Open a terminal (**Terminal > New Terminal**). It opens in the course folder.
2. Run `uv sync`.
3. Click **Select Kernel** > **Python Environments** > `.venv/bin/python`.
4. Run cell 1. It opens the page of CS-2026-0002 inside the notebook.

You should see:

```
scoring.py has no get_score function yet.
Selection score: no score now
```

**Notebook cell 1**

```python
# 1. See the start. You do not need to read this code.
%cd -q "{_dh[0]}/reference-app"
import app

page = app.app.test_client().get("/cases/CS-2026-0002").get_data(as_text=True)
print("Selection score:", page.split("<dd>")[-1].split("<")[0])
```

### Step 2. Put get_score in scoring.py

Run cell 2. It opens `reference-app/scoring.py` and `get_score_from_tuesday.py`. If no file opens, find them in the Explorer, the file list on the left of VS Code.

| What to do | Why |
|---|---|
| Copy the whole function in `get_score_from_tuesday.py`, from `def` to its last `return` | A part of a function stops the page with an error. |
| Paste it in `scoring.py`, between the two `# =====` lines | Above them, `scoring.py` sets `ENDPOINT_URL` and `token`. Below them, `score_for` calls `get_score`. |
| Keep `def` at the left edge | Python reads the indent. |

Save the file (Ctrl+S).

You should see the function between the two `# =====` lines.

**Notebook cell 2**

```python
# 2. Open the files. You do not need to read this code.
%cd -q "{_dh[0]}"
!code reference-app/scoring.py get_score_from_tuesday.py
```

### Step 3. Predict

Suppose that you start the workbench in a terminal where you set no variables. What does the page show as Selection score?

Type your answer between the quotes in cell 3. Capital or small letters, and a full stop, are fine. Other words are not. Run cell 3. After a kernel restart, run cell 3 again before cell 4.

<details><summary>Stuck? The reason</summary>

With no `ENDPOINT_URL`, `score_for` in `scoring.py` makes no call. It returns *no score now*.

</details>

You should see `Your prediction:` and your answer.

**Notebook cell 3**

```python
# 3. Your prediction: Selection score with no variables set.
prediction = ""

print("Your prediction:", prediction or "(none yet)")
```

### Step 4. Set the address and the token

Open a new terminal. It opens in the course folder. Call it the workbench terminal. Run these commands, one at a time:

**Terminal**

```sh
source .venv/bin/activate
cd week-05/day-03/exercise-02-score-on-the-case-page/reference-app
export ENDPOINT_URL="https://<workspace address>/serving-endpoints/learner-NN-case-selection/invocations"
read -rs ENDPOINT_TOKEN
export ENDPOINT_TOKEN
```

1. In the third command, put the trainer's address in place of `<workspace address>`. The command already has `https://`. Put your number in place of `NN`. For example: `https://dbc-1234abcd-0000.cloud.databricks.com/serving-endpoints/learner-07-case-selection/invocations`.
2. `export` gives a variable to the programs that this terminal starts.
3. `read -rs` waits for a value and does not show it. Paste the class's token. Nothing shows. Press Enter.

You should see no output.

### Step 5. Search the files for the token

> Catch it by searching the application's files for the token's first characters before you save your work.

Here, "save" means commit. In the workbench terminal, run:

**Terminal**

```sh
grep -rnF "${ENDPOINT_TOKEN:0:8}" . || echo "No token in the files."
```

`grep` searches this folder's files for the token's first 8 characters, enough to find it without showing it. `||` prints the message when `grep` finds nothing.

You should see `No token in the files.`

- One or two lines: each names a file that holds the token. Delete the token from that file. Run the command again.
- Many lines: `ENDPOINT_TOKEN` is empty, and an empty search matches every line. Do step 4 again.

### Step 6. Start the workbench and open the case page

In the workbench terminal, start the workbench, the Flask app in `app.py`:

**Terminal**

```sh
flask --app app run
```

You should see `Running on http://127.0.0.1:5000`. Open that link (Ctrl+click). If it does not open, run `echo "https://5000-$WEB_HOST"` in a spare terminal. Open the address that it prints. In the case list, click `CS-2026-0002`.

You should see the page of `CS-2026-0002: Copperline Auto Repair`. Its last row is:

```
Selection score   <the value that your endpoint returned>
```

In cell 1 this row showed `no score now`. Now it shows your endpoint's value.

If it shows `no score now`, read the workbench terminal:

- `scoring.py has no get_score function yet`: stop with Ctrl+C. Do step 2 again.
- `ENDPOINT_URL is not set`: stop with Ctrl+C. Do step 4 again.
- Neither: a sleeping endpoint can miss the first call. Wait one minute. Reload. Still `no score now`? Tell the trainer.

Then stop it with Ctrl+C.

### Step 7. Check

Run cell 4. It uses a stand-in endpoint, a small program that answers like yours. It counts three things: `get_score` on the page, no token in the files, and your prediction. The number in `Not yet:` falls as you do each one, and each line names its step. At the end you should see:

`Done: get_score is in its place, the page of CS-2026-0002 shows what it returned, no file holds a token, and your prediction is right.`

**Notebook cell 4**

```python
# 4. Check. You do not need to read this code.
%cd -q "{_dh[0]}"
import importlib
import os
import sys

sys.path.insert(0, os.getcwd())
import check

importlib.reload(check)
print(check.report(globals().get("prediction", "")))
```

### Afterwards, together

1. Why does the workbench read the token from an environment variable, not a secret?
2. Why is a score on the case page worth more than one in a notebook?
3. A new terminal lacks the token. When is that good, and when a problem?

Answer: [`answers/exercise-02-score-on-the-case-page`](../answers/exercise-02-score-on-the-case-page/).

The same exercise in a notebook: [exercise.ipynb](exercise.ipynb).
