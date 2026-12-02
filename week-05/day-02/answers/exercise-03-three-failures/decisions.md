# Exercise 3: decisions

For the trainer. Exercise 3, "Make the call fail three ways, and have your function return no score now for each (we do)", follows the worked example of one call broken three ways on the spare endpoint (the day's deck, slide 52; the exercise is slide 53, its debrief slide 54). Modelled on CS50's Introduction to Programming with Python, problem set 3, "Fuel Gauge" (https://cs50.harvard.edu/python/2022/psets/3/fuel/): catch the exceptions a program meets and answer instead of stopping; its shape only, "Predict, then run"; no proven exercise breaks a call to a serving endpoint. The check is `check.py`; cell 9 runs it.

## 1. Cell 2: the one line

- **The answer.** `return 'no score now'`, under `except requests.exceptions.Timeout:`.
- **Reason.** "In all three cases `get_score` returns *no score now* instead of a score, and does not stop." and the function in the day's curated file, § Tell three failed calls apart, whose `except` branch is that line. Before it is filled, cell 7 stops with `UnboundLocalError: cannot access local variable 'r'`: no response came back, so there is no `r`; step 5 says so before the learner meets it.

## 2. Cells 4 and 5: the codes

- **The answer.** Refused: 401 or 403. Bad request: a code that starts with 4, such as 400. Cell 8 holds the two codes the learner's own cells printed.
- **Reason.** The day's curated file's table: "Refused | Status code 401 or 403" and "Bad request | A 4xx status code, such as 400"; "No Source for this day says which one Databricks sends for a wrong token", nor which 4xx for a missing field. So the check compares cell 8 with what cells 4 and 5 saw, never with a fixed code, and both codes are a trainer gap until a trainer runs it.

## 3. Cells 6 and 7: no answer in time

- **A good prediction.** "No: the time runs out before any response comes back, so there is no status code to read."
- **Reason.** "When the time runs out, Requests raises a `Timeout` exception instead of returning a response. No response arrived, so there is no status code to read." (the day's curated file, § Set how long the code waits). Cell 7 sets the timeout to 0.001 seconds and puts the course's 30 back in a `finally`, so a stop in the call cannot leave the short value for later cells.
- **The value 30.** The course's choice: "No Source for this day gives a number that is right for a scoring call" (the same section). It is long enough for an endpoint that scaled to zero to answer only if it wakes within it; step 2 warns that the first call may wait.

## 4. Optional: whose fault

- **A good answer.** Refused and bad request are the caller's (the token or its rights; the body or the model's code); no answer in time is not known from the call alone. The day's curated file's table, "Who fixes it". Not checked.

## Where it ran

- **Not in Databricks** (the standing limit of 2026-12-01): the trainer gap, with the two codes. The pages behind each step: https://docs.databricks.com/aws/en/machine-learning/model-serving/score-custom-model-endpoints (the call), https://requests.readthedocs.io/en/latest/user/quickstart/#timeouts (the `Timeout` exception), https://docs.databricks.com/aws/en/machine-learning/model-serving/model-serving-debug (4xx and 5xx on Databricks).
- **On the author's computer, 2026-12-02 (UTC),** with the stand-ins of exercise 1's decisions.md (the stand-in waits 0.2 seconds on each request, so that 0.001 seconds runs out): the answer notebook printed `get_score: no` (cell 3), `Status code: 401` and `get_score: no score now` (cell 4), `Status code: 400` and `get_score: no score now` (cell 5), `get_score: no score now` (cell 7) and cell 9's `Done:` line. With cell 2 as the course gives it, cell 7 stopped with the `UnboundLocalError` above and cell 9 printed `Not yet: 1 left.` `commands.sh` printed `Not yet: 5 left.` and the `Done:` line. The codes 401 and 400 are the stand-in's.
