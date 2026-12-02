# Exercise 3: Show the explanation beside the score, write why the case scored as it did, then reload with a wrong token (we do)

**Goal:** After this exercise, you can show on a case page the features that moved its score, and explain them in words an examiner can read.

**Scenario:** The examiner sees the score of case CS-2026-0002 and asks why. You show and write the answer.

**(we do):** you repeat the trainer's steps on your own copy.

**Where you work:** on your Workstation, not in Databricks. The workbench there calls your endpoint in Databricks. Folder: `week-05/day-03/exercise-03-explain-the-score`, with this notebook, two terminals and the browser.

**Cells:** "cell N" is the code cell whose first line is `# N.`. A `%cd` line moves a cell into this folder.

**Done when:** cell 5, the check, prints `Done:`. In your browser, the page of CS-2026-0002 shows the score and three features. With a wrong token, it shows `no score now` and no features.

**Optional part:** Finished early? Restart with the class's token, as in step 6. Find a case whose first line under **Why this score** says "down".

**What you need to know first:** a push is how far one feature moved one case's score, up or down.
**What you have:**

- `reference-app`: the case workbench, a Flask app. `get_score` is already pasted in `reference-app/scoring.py`, between its two `# =====` lines.
- `reference-app/explain.py`: the given function `top_pushes`. It returns a case's three largest pushes from a table that the course made up.
- `why-it-scored.md`: the file for your two sentences.
- From the trainer: the address, the class's token and a wrong token.
- Your endpoint, `learner-NN-case-selection`, with your two-digit learner number, such as `07`. It serves your model from Unity Catalog. If it does not answer, use the name of the spare endpoint, which the trainer started.

**Start from:** `exercise-03-explain-the-score` as the course gives it, at step 1. To start again, run `python3 reset.py exercise-03-explain-the-score` in the course folder.

### Step 1. See the start

If the kernel is not the course folder's `.venv/bin/python`:

1. In a terminal in the course folder, run `uv sync`.
2. Click **Select Kernel** > **Python Environments** > `.venv/bin/python`.

Run cell 1. It shows the line of `reference-app/app.py` that turns the explanation on.

You should see `SHOW_EXPLANATION = False`.

**Notebook cell 1**

```python
# 1. See the start. You do not need to read this code.
%cd -q "{_dh[0]}/reference-app"
print(next(line for line in open("app.py") if line.startswith("SHOW_EXPLANATION")))
```

### Step 2. Turn on the explanation

Run cell 2. It opens `reference-app/app.py`. Else find it in the Explorer, VS Code's file list.

| The line | Change it to | Why |
|---|---|---|
| `SHOW_EXPLANATION = False`, under `# Change False to True to show the explanation beside the score.` | `SHOW_EXPLANATION = True` | "The function that returns them is given. You change one marked line to turn it on." |

Save the file (Ctrl+S). Run cell 1 again.

You should see `SHOW_EXPLANATION = True`.

**Notebook cell 2**

```python
# 2. Open the file. You do not need to read this code.
%cd -q "{_dh[0]}"
!code reference-app/app.py
```

### Step 3. Start the workbench and read the page

Open a new terminal. This is the workbench terminal. It opens in the course folder. Run these commands, one at a time:

**Terminal**

```sh
source .venv/bin/activate
cd week-05/day-03/exercise-03-explain-the-score/reference-app
export ENDPOINT_URL="https://<workspace address>/serving-endpoints/learner-NN-case-selection/invocations"
read -rs ENDPOINT_TOKEN
export ENDPOINT_TOKEN
flask --app app run
```

1. In the third command, put the trainer's address, with no `https://`, in place of `<workspace address>`. Put your number in place of `NN`. For example: `https://dbc-1234abcd-0000.cloud.databricks.com/serving-endpoints/learner-07-case-selection/invocations`.
2. `export` gives a variable to the programs that this terminal starts.
3. `read -rs` waits for the token. Paste the class's token. Nothing shows. Press Enter.
4. `flask --app app run` starts the workbench. It prints `Running on http://127.0.0.1:5000`. Open that link (Ctrl+click).
5. If the link does not open, run `echo "https://5000-$WEB_HOST"` in a spare terminal. Open the address that it prints.
6. Click `CS-2026-0002` in the case list.

You should see your endpoint's value as Selection score. Under it, **Why this score** shows:

```
The three features that moved this case's score most, the largest first.
Other income (line 8): pushed the score up
Deduction as a share of adjusted gross income: pushed the score up
Tax withheld (line 25): pushed the score down
```

Still `no score now` after a minute and a reload? Tell the trainer.

### Step 4. Write two sentences for the examiner

Run cell 3. It opens `why-it-scored.md`. Write two sentences in your own words, under its comment line. Save the file.

| Your sentences | Why |
|---|---|
| Name two of the three features, in plain words such as "other income", and which way each pushed | "Your sentences take the same form: name the feature in plain words and say which way it pushed." |
| Claim no cause | "Do not write that the feature *caused* the score to be right." |

The check needs two feature names, up or down, and no word starting with "caus" ("because" is fine).

<details><summary>Stuck? One way to say it</summary>

Other income and the deduction as a share of adjusted gross income pushed this case's score up the most. The tax withheld pushed it down.

</details>

You should see your sentences.

**Notebook cell 3**

```python
# 3. Open your file for the examiner. You do not need to read this code.
%cd -q "{_dh[0]}"
!code why-it-scored.md
```

### Step 5. Predict the page with a wrong token

The endpoint refuses a call with a wrong token. What does the page then show in the row Selection score?

Type your answer between the quotes in cell 4. Capital or small letters, and a full stop, are fine. Other words are not. Run cell 4. After a kernel restart, run cell 4 again before cell 5.

<details><summary>Stuck? The reason</summary>

For a refused call, `get_score` returns *no score now*.

</details>

You should see `Your prediction:` and your answer.

**Notebook cell 4**

```python
# 4. Your prediction: Selection score with a wrong token.
prediction = ""

print("Your prediction:", prediction or "(none yet)")
```

### Step 6. Reload the page with a wrong token

If you closed the workbench terminal, run the first three commands of step 3 again in a new one.

1. If the workbench runs, stop it with Ctrl+C.
2. Run the commands below. At `read -rs`, paste the wrong token. Press Enter.
3. Reload the page.

**Terminal**

```sh
read -rs ENDPOINT_TOKEN
export ENDPOINT_TOKEN
flask --app app run
```

You should see the row Selection score with `no score now`, and no **Why this score**. "With no score there is nothing to explain."

Stop the workbench with Ctrl+C.

### Step 7. Check

Run cell 5. It uses a stand-in endpoint, a small program that answers like yours. It counts four things: the explanation, the refused call, your sentences and your prediction. The number in `Not yet:` falls as you do each one, and each line names its step. At the end you should see:

`Done: the page of CS-2026-0002 shows three features beside the score, and no score now with no features. Your two sentences and your prediction are right.`

**Notebook cell 5**

```python
# 5. Check. You do not need to read this code.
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

1. Why does the page show each push's direction but not its number?
2. Why can your sentences not tell the examiner that the selection is right?
3. The course made up these pushes. What would you check before an examiner trusts them?

Answer: [`answers/exercise-03-explain-the-score`](../answers/exercise-03-explain-the-score/).

The same exercise in a notebook: [exercise.ipynb](exercise.ipynb).
