# Exercise 2: Compare one feature in the replayed batch with the training data, say whether it has drifted, then record your action and why (we do)

**Goal:** After this exercise, you can compare one feature of incoming requests with the training data, say whether it has drifted, and record an action with its reason.

**Scenario:** A batch of requests has come in, replayed in the form of an inference table. You compare one feature with the training data. Then you decide what to do, and write it down for the next person.

**(we do):** you do what the trainer just showed.

**Where you work:** this notebook, `week-05/day-04/exercise-02-one-feature-one-action/exercise.ipynb`, in your Git folder of the course in Databricks.

**Done when:** Cell 5 prints `Done:`.

It checks that cell 2 holds a prediction, and that the record in cell 4 is complete and fits the case.

**Cells:** a cell's number is the `# N.` comment on its first line. Do not use the gray number that Databricks shows.

**Optional part:** Finished early? Compare a second feature in cell 3.

**What you have:**

- `course.returns.model_train`, the course's made-up training data: the reference set.
- `course.returns.replayed_batch`, the replayed batch: the current set. Each row is one request and its response.
- `drift.py` and `check.py`, given code beside this notebook.
- Two facts about the case:
  - Version 1 is the version in use. No new version was promoted (put in use in place of version 1) after the batch's requests came in.
  - No true answers exist yet for the returns in the batch. Nobody knows yet which of them really had a problem.

**Start from:** this notebook, pulled today, as the course gives it, attached to the compute the trainer names. You need nothing from an earlier exercise. To start again, put back the empty quotes `""` and `None` in cells 2, 3 and 4, as this page shows each cell. Then run the cells again from cell 1.

### Before step 1. Pull today's files

**Why:** the course changes exercises between days, and only a pull brings in the current version.

In your Git folder of the course, open the branch menu, then choose **Pull**.

You should see: this exercise's folder, `week-05/day-04/exercise-02-one-feature-one-action`, named exactly as in this README, and its notebook, `exercise.ipynb`, in it.

### Step 1. Load the two sets

1. Run cell 1. It reads both tables.

You should see the number of rows in each set, then the twelve features.

```python
# 1. Load the two sets. You do not need to change this cell. It runs drift.py, beside this notebook.
import os, sys
sys.path.insert(0, os.getcwd())  # the folder of this notebook, which holds drift.py and check.py
import drift

train, batch = drift.load(spark)
print(len(train), "returns in the training data,", len(batch), "requests in the replayed batch")
print("The twelve features:", ", ".join(drift.FEATURES))
```

### Step 2. Predict, then compare wages_amt

The day's reading says of the replayed batch: "One feature in it was changed on purpose." `wages_amt` is the wages on the return, an amount in dollars ("amt" means amount). You say what you expect before you look, so that the result can surprise you. Cell 5 checks only that you wrote a prediction, not that it was right. Do not change it after you see the result.

1. Predict: will the two averages of `wages_amt` be close or well apart? In cell 2, type `close` or `apart` between the quotes.
2. Run cell 2.
3. In cell 3, type `wages_amt` between the quotes.
4. Run cell 3.

You should see four numbers: the training average, the batch average, the change, and the share. The share is the change divided by the training average.

```python
# 2. Your prediction for wages_amt: close or apart.
prediction = ""

print(f"You predict that the two averages of wages_amt are {prediction}." if prediction else "Type close or apart between the quotes.")
```

```python
# 3. Compare one feature. Type a feature from cell 1's list between the quotes.
feature = ""

if feature not in drift.FEATURES:
    print("Type one feature from cell 1's list between the quotes.")
else:
    training_average = round(float(train[feature].mean()), 3)  # the reference set
    batch_average = round(float(batch[feature].mean()), 3)     # the current set
    change = round(batch_average - training_average, 3)
    share = round(change / training_average, 3) if training_average else None
    print(f"{feature}: training average {training_average}, batch average {batch_average}")
    print(f"change {change}, share of the training average {share}")
```

### Step 3. Find the feature that moved

The share puts dollars and ratios on one scale. Only one feature was changed, so one share stands far from the others. The eleven others sit near 0.

1. In cell 3, type the first feature of cell 1's list.
2. Run cell 3.
3. Type the next feature of the list in cell 3. Run cell 3 again.
4. Go down the list until one share stands far from the others. If `wages_amt` already showed it in step 2, it is that feature.

Step 4 records that feature.

### Step 4. Choose the action, and write the record

The day's reading gives the three actions:

| Action | When it fits |
|---|---|
| Retrain | the returns really changed, and you have newer data with answers |
| Roll back | the trouble started with a version you just promoted |
| Accept | the change is small, harmless, or you cannot yet tell |

Fill each value in cell 4. Type a number in place of `None`, with no quotes. Type text between the quotes.

| Value | What to write | Why |
|---|---|---|
| `feature` | the feature from step 3 | it might have drifted |
| `training_average`, `batch_average` | the two averages, as cell 3 printed them | what you saw |
| `change` | the change, as cell 3 printed it, with its minus sign if it has one | the size of the move |
| `action` | the action whose condition the two facts under What you have meet, in small or capital letters | a large move still fits accept when you cannot yet tell |
| `reason` | one or two sentences: whether the feature might have drifted, why this action, and what you check next | it shows a judgment, not a guess |
| `name`, `date` | your name, and today's date such as `2026-12-10` | who decided, and when |

Run cell 4. You should see your record printed.

```python
# 4. Your record. Fill each value.
record = {
    "feature": "",
    "training_average": None,
    "batch_average": None,
    "change": None,
    "action": "",   # retrain, roll back or accept
    "reason": "",
    "name": "",
    "date": "",
}
print(record)
```

### Step 5. Check

1. Run cell 5. It prints `Done:`, or `Not yet:` and what is left.
2. Change what it names.
3. Run the cell you changed.
4. Run cell 5 again.

```python
# 5. Check. You do not need to read this code. It runs check.py, beside this notebook.
import check

print(check.in_notebook(globals()))
```

### Finished early?

1. In cell 3, type a feature whose share was near 0 in step 3.
2. Run cell 3.

Can you write that this feature has not drifted?

### Afterwards, together

1. Why do two close averages not prove that nothing moved?
2. Why would retraining on a broken feature make things worse?
3. Why write a record even when your action is to accept?

The answer, after you try: [`answers/exercise-02-one-feature-one-action`](https://github.com/GitRollTraining/irs-bpa-to6-2026-11-02-exercises/tree/main/week-05/day-04/answers/exercise-02-one-feature-one-action).
