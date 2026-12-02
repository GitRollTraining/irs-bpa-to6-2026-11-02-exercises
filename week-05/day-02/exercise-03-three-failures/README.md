# Exercise 3: Make the call fail three ways, and have your function return no score now for each (we do)

**Goal:** After this exercise, you can tell three failed calls apart and have your function answer each with no score now instead of stopping.

**Scenario:** An examiner's case page must not hang, or show an error, when the endpoint refuses the call, gets a bad request, or does not answer in time. You break the call each way and make your function answer each one.

**(we do):** you do the steps that the trainer just showed, on your own endpoint.

**AI tool:** none.

**Where you work:** this notebook, `week-05/day-02/exercise-03-three-failures/exercise.ipynb`, in your Git folder of the course in Databricks, attached to the compute the trainer names. Close each tip, environment version question or Genie Code offer that Databricks shows. They change nothing you need.

**Done when:** Each of the three failed calls gets no score now, and one call gets a score.

**The check:** Cell 9 prints `Done:` when five things are true: cell 3 got a score; cells 4, 5 and 7 each got `no score now`; cell 6 holds your prediction; and cell 8 holds the two status codes that cells 4 and 5 printed.

**Cells:** a cell's number is the `# N.` comment on its first line. Text cells have no number. Do not use the gray number that Databricks shows.

**The day's reading:** today's text on the course's week page, linked from today's Classroom post; the trainer taught from it. A quote marked "(the day's reading)" comes from it.

**Optional part:** Finished early? Cell 10 asks whose fault each failure is.

**What you have:**

- `request.json`, beside this notebook: one return that the course made up, in Monday's form. Cell 1 reads it.
- `check.py`, given code beside this notebook. Cell 9 runs it.
- A serving endpoint: your own, or the trainer's spare endpoint. The class's token, in a secret that the trainer made before class.
- In cells 4, 5 and 7: a made-up wrong token, a return with one field taken out, and a timeout that is far too short. Each cell puts the right value back after its call.

**Start from:** this notebook as the course gives it. No earlier exercise is needed: cell 2 gives the function from the talk, with one line left for you. New here: a timeout, and an answer in place of a score.

### Step 1. Type your endpoint's name, then run the setup

1. In cell 1, type your endpoint's name in place of `learner-NN-case-selection`, such as `learner-07-case-selection` (NN is your number in the course, as in your schema `course.learner_NN`). It is your serving endpoint's name, as the **Serving** page shows it. If you have none, type the name of the spare endpoint that the trainer gives you: it serves the same course model, so you do not need an earlier exercise.
2. Run cell 1.

You should see `Your endpoint's address:` and an address that ends with your endpoint's name and `/invocations`. Cell 1 also reads the token, the proof of who is calling, from a secret: the place Databricks keeps it. It does not print it.

Cell 1 also sets `TIMEOUT_SECONDS`, how long the call waits for the response. The day's reading: "No Source for this day gives a number that is right for a scoring call; the value in the cell is the course's choice."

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
TIMEOUT_SECONDS = 30  # how long the call waits for the response: the course's choice
results = {}        # what get_score returned for each call, by name
seen = {}           # the status code of each failed call, by name
```

### Step 2. Run the function, and get one score

Cell 2 holds `get_score`. Its `try` and `except` branch runs the call and catches the `Timeout` exception. The line under `except` is yours, in step 5. Leave it for now.

1. Run cell 2. You should see `get_score is ready.`
2. Run cell 3. It calls `get_score` on the return.

You should see the score. An endpoint that scales to zero stops while no request comes, and the first request waits while it starts again. If cell 3 stops with an error that names `r`, or prints `no score now`, the endpoint was still starting. Wait a minute. Then run cell 3 again. After five minutes, tell the trainer.

Notebook cell 2:

```python
# 2. get_score: one return in, its score or 'no score now' out. Fill the one line marked below.
def get_score(case):
    try:
        r = requests.post(
            ENDPOINT_URL,
            headers={'Authorization': f'Bearer {token}'},
            json={'dataframe_split': {'columns': COLUMNS, 'data': [case]}},
            timeout=TIMEOUT_SECONDS,
        )
    except requests.exceptions.Timeout:
        ...  # your one line: what get_score returns when no answer came in time
    if r.status_code != 200:
        return 'no score now'
    return r.json()['predictions'][0]

print("get_score is ready.")
```

Notebook cell 3:

```python
# 3. One call that works. You do not need to change this cell.
results["answered"] = get_score(case)
print("get_score:", results["answered"])
```

### Step 3. Refused: a wrong token

1. Run cell 4. It sends the call once with a made-up token and prints the status code. Then it calls `get_score` with the same token. Last, it puts the right token back. `finally` runs that last line even if the call stops.

You should see `Status code: 401` or `Status code: 403`, then `get_score: no score now`. If you see another code, note it and tell the trainer. The day's reading: "401 means the endpoint does not know who you are, and 403 means it knows and the answer is no."

Notebook cell 4:

```python
# 4. Refused: a wrong token. You do not need to change this cell.
right_token = token
token = "not-a-real-token"  # made up for this cell
try:
    r = requests.post(ENDPOINT_URL, headers={'Authorization': f'Bearer {token}'},
                      json={'dataframe_split': {'columns': COLUMNS, 'data': [case]}}, timeout=TIMEOUT_SECONDS)
    seen["refused"] = r.status_code
    print("Status code:", r.status_code)
    results["refused"] = get_score(case)
    print("get_score:", results["refused"])
finally:
    token = right_token  # the right token again, even if the call above stops
```

### Step 4. Bad request: a field missing

1. Run cell 5. It takes the first field out of the return, sends the call and prints the status code. Then it calls `get_score`. Last, it puts the field back.

You should see a status code that starts with 4, such as `400`, then `get_score: no score now`. Note the code. A code that starts with 4 means "the client seems to have erred" (the day's reading). Cell 5 puts the field back itself.

Notebook cell 5:

```python
# 5. Bad request: the first field taken out. You do not need to change this cell.
all_columns, all_values = COLUMNS, case
COLUMNS, case = COLUMNS[1:], case[1:]  # one field fewer
try:
    r = requests.post(ENDPOINT_URL, headers={'Authorization': f'Bearer {token}'},
                      json={'dataframe_split': {'columns': COLUMNS, 'data': [case]}}, timeout=TIMEOUT_SECONDS)
    seen["bad request"] = r.status_code
    print("Status code:", r.status_code)
    results["bad request"] = get_score(case)
    print("get_score:", results["bad request"])
finally:
    COLUMNS, case = all_columns, all_values  # the whole return again, even if the call above stops
```

### Step 5. No answer in time: predict, run, then fill your line

Cell 7 sets a timeout of one thousandth of a second, far too short on purpose. The day's reading: "When the time runs out, Requests raises a `Timeout` exception instead of returning a response."

1. In cell 6, predict between the quotes: will cell 7 print a status code? Write yes or no, and why. Cell 9 checks only that your prediction is there. The trainer asks for your reason after the exercise.
2. Run cell 6.
3. Run cell 7. While the `...` line is not yet filled, it stops with an error that names `r`: no response came back, so there is no `r` to read.
4. In cell 2, replace the `...` line with the one line that returns `'no score now'`, as the line under `if` does. Keep its indent. The comment can go.
5. Run cell 2.
6. Run cell 7 again.

You should see `get_score: no score now`, and no status code.

Notebook cell 6:

```python
# 6. Your prediction: will cell 7 print a status code? Write yes or no, and why.
prediction = ""

print(prediction or "Write your prediction between the quotes.")
```

Notebook cell 7:

```python
# 7. No answer in time: a timeout far too short. You do not need to change this cell.
TIMEOUT_SECONDS = 0.001  # one thousandth of a second, on purpose
try:
    results["no answer in time"] = get_score(case)
    print("get_score:", results["no answer in time"])
finally:
    TIMEOUT_SECONDS = 30  # the course's value again, even if the call above stops
```

### Step 6. Write down the two codes you saw

1. In cell 8, type the status code that cell 4 printed between the first pair of quotes, such as `"401"`.
2. Type the one that cell 5 printed between the second pair.
3. Run cell 8.

You should see the two codes printed back.

Notebook cell 8:

```python
# 8. The status codes you saw in cells 4 and 5.
refused_code = ""
bad_request_code = ""

print("Refused:", refused_code or "?", "| Bad request:", bad_request_code or "?")
```

### Step 7. Check

1. Run cell 9. It prints `Done:`, or `Not yet:` and what is left.

A network problem is not one of the three. If a cell stops with `ConnectionError`, tell the trainer: today's function does not catch it.

Notebook cell 9:

```python
# 9. Check. You do not need to read this code. It runs check.py, beside this notebook.
import check

print(check.in_notebook(globals()))
```

### Finished early?

Optional: cell 9 does not check it.

1. In cell 10, write which of the three failures is the caller's fault, and which is the endpoint's, or whether you cannot tell.
2. Run cell 10.

Notebook cell 10:

```python
# 10. Optional: whose fault is each failure?
whose_fault = ""

print(whose_fault or "Write your answer between the quotes.")
```

### Afterwards, together

1. Why does the timeout give you no status code to read?
2. Why must the status code be checked before the score is read?
3. Which of the three failures would you report to the endpoint's owner, and why?

The answer, after you try: [`answers/exercise-03-three-failures`](https://github.com/GitRollTraining/irs-bpa-to6-2026-11-02-exercises/tree/main/week-05/day-02/answers/exercise-03-three-failures).
