# Exercise 1: Call your endpoint from Python, and print the status code and the score (we do)

**Goal:** After this exercise, you can send one return to your endpoint from Python and read the status code and the score.

**Scenario:** Query endpoint asks an endpoint by hand. The case workbench will ask it from code. You make the same request from a notebook cell.

**(we do):** you do the steps that the trainer just showed, on your own endpoint.

**AI tool:** none.

**Where you work:** this notebook, `week-05/day-02/exercise-01-call-from-python/exercise.ipynb`, in your Git folder of the course in Databricks, attached to the compute the trainer names. Close each tip, environment version question or Genie Code offer that Databricks shows. They change nothing you need.

**Done when:** Cell 2 prints `200`, then your return's score.

**The check:** Cell 4 prints `Done:` when three things are true: cell 1 holds your endpoint's name, cell 2's call came back with status code 200 and a score under `predictions`, and cell 3 holds your sentence.

**Cells:** a cell's number is the `# N.` comment on its first line. Text cells have no number. Do not use the gray number that Databricks shows.

**The day's reading:** today's text on the course's week page, linked from today's Classroom post; the trainer taught from it. A quote marked "(the day's reading)" comes from it.

**Optional part:** Finished early? Cell 5 asks you to put the call in a function.

**What you have:**

- `request.json`, beside this notebook: one return that the course made up, in Monday's form, `dataframe_split`. Cell 1 reads it.
- `check.py`, given code beside this notebook. Cell 4 runs it.
- A serving endpoint: your own, or the spare endpoint that the trainer started before class, which serves the same course model. The trainer gives you its name.
- The class's token, in a secret that the trainer made before class. Cell 1 reads it. You do not see it.

**Start from:** this notebook as the course gives it. No earlier exercise is needed. New here: a status code and a token.

### Step 1. Type your endpoint's name, then run the setup

1. In cell 1, type your endpoint's name in place of `learner-NN-case-selection`, such as `learner-07-case-selection` (NN is your number in the course, as in your schema `course.learner_NN`). It is your serving endpoint's name, as the **Serving** page shows it. If you have none, type the name of the spare endpoint that the trainer gives you: it serves the same course model, so you do not need an earlier exercise.
2. Run cell 1.

You should see `Your endpoint's address:` and an address that ends with your endpoint's name and `/invocations`. Cell 1 also reads the token, the proof of who is calling, from a secret: the place Databricks keeps it. It does not print it.

Notebook cell 1:

```python
# 1. Your endpoint's name. Type yours in place of learner-NN-case-selection.
endpoint_name = "learner-NN-case-selection"

# You do not need to change the lines below.
import json, os, sys
import requests
from databricks.sdk import WorkspaceClient  # Databricks' helper that knows your workspace's address

sys.path.insert(0, os.getcwd())  # the folder of this notebook, which holds check.py and request.json
assert endpoint_name != "learner-NN-case-selection", "Type your endpoint's name, such as learner-07-case-selection."
host = WorkspaceClient().config.host  # your workspace's address
ENDPOINT_URL = f"{host}/serving-endpoints/{endpoint_name}/invocations"
token = dbutils.secrets.get(scope="course-week-05", key="endpoint-token")  # the token, read from a secret
given = json.load(open("request.json", encoding="utf-8"))["dataframe_split"]  # one made-up return
COLUMNS = given["columns"]  # the column names, in the order of the model's signature
case = given["data"][0]     # one return's values, in that order
print("Your endpoint's address:", ENDPOINT_URL)
```

### Step 2. Send the return, and read the status code first

The trainer just made this call on the spare endpoint. Now you make it on yours.

1. Run cell 2.

Cell 2 sends an HTTP request: the address, a header with the token, and Monday's body. Then it prints two things, in this order:

1. The status code: `200`. The day's reading: "The 200 (OK) status code indicates that the request has succeeded."
2. The score for your return: the first value under `predictions`. Cell 2 reads it only after a 200.

You should see `200` on the first line, and the score on the second.

An endpoint that scales to zero stops while no request comes. The first request then waits while it starts again. Wait for the cell to finish. After five minutes, see "If cell 2 does not print 200".

Notebook cell 2:

```python
# 2. Send one return to your endpoint. You do not need to change this cell.
r = requests.post(
    ENDPOINT_URL,
    headers={'Authorization': f'Bearer {token}'},  # the token, in the course's form
    json={'dataframe_split': {'columns': COLUMNS, 'data': [case]}},
)
print(r.status_code)
if r.status_code == 200:
    print(r.json()['predictions'][0])
```

### Step 3. Say why the status code comes first

The day's reading quotes the Requests documentation:

> It should be noted that the success of the call to `r.json()` does **not** indicate the success of the response.

1. In cell 3, write one sentence between the quotes: why does cell 2 print the status code before it reads the score?
2. Run cell 3.

You should see your sentence. Cell 4 checks only that a sentence is there. The trainer asks for it after the exercise.

Notebook cell 3:

```python
# 3. Your sentence: why does cell 2 read the status code before the score?
why_status_first = ""

print(why_status_first or "Write your sentence between the quotes.")
```

### Step 4. Check

1. Run cell 4. It prints `Done:`, or `Not yet:` and what is left.
2. Fix each thing it names. Each line names the cell and the step.
3. Run cell 4 again.

Notebook cell 4:

```python
# 4. Check. You do not need to read this code. It runs check.py, beside this notebook.
import check

print(check.in_notebook(globals()))
```

### If cell 2 does not print 200

- **401 or 403:** the endpoint did not accept the caller. Tell the trainer. The token or its rights are not set up for you.
- **404:** the address names no endpoint. Check the name in cell 1 against the **Serving** page, letter by letter. Then run cells 1 and 2 again.
- **Another code, or no answer after five minutes:** tell the trainer. The trainer gives you the spare endpoint's name for cell 1.

### Finished early?

Optional: cell 4 does not check it.

Cell 5 holds cell 2's call inside a function, `get_score`. Its last line is left for you.

1. In cell 5, replace the `...` after `return` with the part of cell 2 that reads the score: `r.json()['predictions'][0]`.
2. Run cell 5. It calls your function twice, with the same return: a function is code you can run again for each return.

You should see the score twice, one line for each call. This short function reads no status code. The function in exercise 3 reads it first.

Notebook cell 5:

```python
# 5. Optional: the call as a function, called twice. Fill the line marked below.
def get_score(case):
    r = requests.post(
        ENDPOINT_URL,
        headers={'Authorization': f'Bearer {token}'},
        json={'dataframe_split': {'columns': COLUMNS, 'data': [case]}},
    )
    return ...  # your line: the part of cell 2 that reads the score

print(get_score(case))
print(get_score(case))
```

### Afterwards, together

1. Why read the status code before the score?
2. What did the endpoint need from your call that Query endpoint gave it for you?
3. What can go wrong with this call that could not go wrong with a function in your own notebook?

The answer, after you try: [`answers/exercise-01-call-from-python`](https://github.com/GitRollTraining/irs-bpa-to6-2026-11-02-exercises/tree/main/week-05/day-02/answers/exercise-01-call-from-python).
