# Exercise 1: Send twenty calls, three of them broken, then read your endpoint's metrics and write whether it is answering (we do)

**Goal:** After this exercise, you can read your endpoint's metrics after a burst of calls you know, and say whether it answers as it should.

**Scenario:** If the endpoint does not answer, no score reaches the examiner's case page. You send twenty calls, three broken on purpose. Then you compare the screen with what you expected.

**Where you work:** this notebook, `week-05/day-04/exercise-01-twenty-calls-your-verdict/exercise.ipynb`, in your Git folder of the course in Databricks, and the **Metrics** tab of your endpoint.

**Done when:** Cell 6 prints `Done:`.

It checks your prediction in cell 3. It cannot see your screen. It checks that cell 5 follows step 5's rules from your numbers and cell 4.

**Cells:** a cell's number is the `# N.` on its first line, not the gray number of Databricks.

**Quotes:** "(the day's reading)" is the course's text for today, "(Tuesday's reading)" for Tuesday.

**What you have:**

- Your endpoint, `learner-NN-case-selection` (NN is your number). The trainer also names a spare endpoint that serves the same model.
- `course.returns.model_train`, a made-up training set in Unity Catalog. Cell 2 loads twenty returns for cell 4.
- `supply.py` (the course's copy of `get_score`, as written on Tuesday) and `check.py`, beside this notebook.
- The class's token, in a secret: a value that code reads by name. Its scope is the named collection of secrets that holds it.

**Start from:** this notebook, pulled today, as the course gives it, attached to the compute the trainer names. No earlier exercise is needed.

### Before step 1. Pull today's files

**Why:** the course changes exercises between days, and only a pull brings in the current version.

In your Git folder of the course, open the branch menu, then choose **Pull**.

You should see: this exercise's folder, `week-05/day-04/exercise-01-twenty-calls-your-verdict`, named exactly as in this README, and its notebook, `exercise.ipynb`, in it.

### Step 1. Wake your endpoint

1. In cell 1, type your endpoint's name in place of `learner-NN-case-selection`, such as `learner-07-case-selection`.
2. Run cell 1.
3. Run cell 2. It connects `get_score` to the endpoint and sends one good call.

You should see `learner-07-case-selection answered: a score came back. You can go on.`, with your number.

Cell 2's call also wakes an endpoint that scaled to zero. If cell 2 prints `No score yet`, wait one minute. Then run cell 2 again. After three `No score yet` lines, use the spare endpoint. Type its name in cell 1. Then run cell 1. Then run cell 2.

Notebook cell 1:

```python
# 1. Your endpoint's name.
endpoint_name = "learner-NN-case-selection"

import os, sys
sys.path.insert(0, os.getcwd())  # finds supply.py and check.py
assert endpoint_name != "learner-NN-case-selection", "Type the endpoint's name."
print("You send the burst to:", endpoint_name)
```

Notebook cell 2:

```python
# 2. Connect and wake the endpoint. You do not need to change this cell.
import supply

token = dbutils.secrets.get(scope="course-week-05", key="endpoint-token")  # the class's token
host = spark.conf.get("spark.databricks.workspaceUrl")                    # this workspace's address
supply.connect(spark, endpoint_name, host, token)
print(supply.wake())
```

### Step 2. Predict, before the burst

The burst breaks three calls on purpose. How many of the three will the request error rate count?

First rule: what the code sees (Tuesday's reading, the burst's words in parentheses):

| The failure | What the code sees |
|---|---|
| Refused (a wrong token) | Status code 401 or 403 |
| Bad request (a required field left out) | A 4xx status code, such as 400 |
| No answer in time (a timeout far too short) | A `Timeout` exception, and no status code |

Second rule: what the error rate counts (the day's reading):

> A failed call is a response with a 4xx or 5xx status code.

> A call your code times out, with no response, is in this training's reading not counted.

The burst's timeout is one thousandth of a second, so your code gives up on that call before a response comes back. A 401 or 403 is a 4xx. If your screen shows another number, `as_expected` is `"no"`: a good result.

1. In cell 3, type your number in place of `None`.
2. Run cell 3.

You should see `You predict` and your number.

Notebook cell 3:

```python
# 3. Your prediction.
counted_failures = None

print(f"You predict {counted_failures}." if counted_failures is not None else "Type a number.")
```

### Step 3. Send the burst

1. Run cell 4. It waits for the next minute to start, so that all twenty calls fall in one minute.

You should see six lines. Line 1 is the burst's time in UTC. Lines 2 to 4 are the broken calls. Line 6 is the minute to read. If the other 17 each got a score, line 5 is `The other 17 calls: status 200 each time, and get_score returned a score.`

Notebook cell 4:

```python
# 4. The burst. You do not need to change this cell.
burst = supply.send_burst()
print(supply.describe(burst))
```

### Step 4. Read the Metrics tab

1. In the left sidebar, click **Serving**. This page is the Serving UI.
2. Click your endpoint's name.
3. Click the **Metrics** tab.
4. Find the burst's minute on the request rate chart: the point where it jumps up: about 0.33 a second, for twenty calls in one minute. Cell 2's single call is a small point a few minutes before it. The chart can show your local time, not UTC.
5. Hold the pointer on each chart at that point. Read the value as the chart shows it.

If a point covers more than one minute, choose a shorter time range on the tab. You should see small decimals: each rate is the calls in one minute divided by 60 (the day's reading).

If a chart does not show the burst yet, wait one minute. Then refresh the page in the browser.

### Step 5. Write your verdict

1. In cell 5, type the four numbers.
2. Run cell 5. It prints each rate times 60: the calls and the failed calls in the minute.
3. Type `"yes"` or `"no"` for each answer, by the rules below.
4. Run cell 5 again.

Cell 5 rounds each count, so 0.3 and 0.33 both give about twenty calls. Cell 5 is your whole verdict. You say it in plain words afterwards, together.

| Line in cell 5 | What to write |
|---|---|
| `request_rate`, `error_rate` | the two rates at the burst's minute, 0 if none |
| `p50_ms`, `p99_ms` | the two latency values there: P50 a typical call, P99 a slow one |
| `as_expected` | `"yes"` if the failed calls that cell 5 prints are your number in cell 3 (expected against seen), else `"no"` |

`answering` is `"yes"` only if all three are true, else `"no"`. Your prediction plays no part:

1. Cell 4's fifth line says that the 17 calls you did not break each returned a score. If not, `answering` is `"no"`, and cell 6 can still print `Done:`.
2. The failed calls that cell 5 prints are 3 or fewer. You broke three on purpose, so a fourth failure is one that you did not cause: a fault.
3. P99 is less than 30,000 ms, the timeout of `get_score` (30 seconds). A slower call leaves the case page with no score.

On the spare endpoint, other learners' calls share the minute. There, use only rules 1 and 3. `as_expected` is then your own judgment.

Notebook cell 5:

```python
# 5. Your verdict.
request_rate = None   # requests a second
error_rate = None     # request errors a second
p50_ms = None         # latency, P50, in milliseconds
p99_ms = None         # latency, P99, in milliseconds
as_expected = ""      # "yes" or "no"
answering = ""        # "yes" or "no"

if request_rate is not None and error_rate is not None:
    print("Calls in the minute:", round(request_rate * 60), "| Failed calls in the minute:", round(error_rate * 60))
print("As expected:", as_expected or "type yes or no", "| Answering:", answering or "type yes or no")
```

### Step 6. Check

1. Run cell 6. It prints `Done:`, or `Not yet:` and what is left.
2. Fix each item. Then run cell 6 again.

Notebook cell 6:

```python
# 6. Check. You do not need to read this code.
import check

print(check.in_notebook(globals()))
```

### Finished early?

Optional: cell 6 does not check it.

The day's reading: "When an endpoint scales to zero, there is additional latency, also referred to as a cold start, when the endpoint scales back up to serve requests."

1. In cell 7, type the name of the line in cell 5 that would show a cold start first.
2. Run cell 7.

Notebook cell 7:

```python
# 7. Optional: which line of cell 5 would show a cold start first?
cold_start_line = ""

print(cold_start_line or "Type the line's name between the quotes, such as request_rate.")
```

### Afterwards, together

1. Errors rise tomorrow. Why can the screen not say what broke?
2. Your typical call was fast. Why can the page show no score?
3. Which limit would you set for a healthy endpoint, and why?

The answer, after you try: [`answers/exercise-01-twenty-calls-your-verdict`](https://github.com/GitRollTraining/irs-bpa-to6-2026-11-02-exercises/tree/main/week-05/day-04/answers/exercise-01-twenty-calls-your-verdict).

The course made up every file and every value in this exercise.
