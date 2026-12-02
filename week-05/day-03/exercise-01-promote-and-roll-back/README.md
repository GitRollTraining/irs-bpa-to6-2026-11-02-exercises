# Exercise 1: Register version 2, move the champion alias to it, then roll back to version 1 and record why (we do)

**Goal:** After this exercise, you can promote a new version by moving the alias champion, roll back to the last good version, and record why.

**Scenario:** A retrained model is ready. You put it in use. Then a message says that it misses cases that version 1 caught. You put version 1 back and write down why.

**Where you work:** this notebook, `week-05/day-03/exercise-01-promote-and-roll-back/exercise.ipynb`, then Catalog Explorer, both in Databricks. The notebook is in the course's Git folder, your copy of the course's files in Databricks. To get today's files, click the branch name beside the notebook's name. Then click **Pull**.

**Done when:** on your model's page in Catalog Explorer, version 1 has the alias champion and version 2 has your reason. Your endpoint serves version 1. Cell 7 prints `Done:` when these are true and cell 5 holds the right prediction.

**What you change:** two values only: your schema in cell 1 and your prediction in cell 5.

**The day's reading:** today's text on the week page.

**What you have:**

- `missed-cases.md`: a message from the case review team, the examiners who check selected returns. The course made it up.

**Start from:** this notebook, attached to compute, the machine that runs the cells. At the top of the notebook, open the compute menu. Select the compute that the trainer names. Cell 2 supplies your model, the retrained model and your endpoint if missing. You need no earlier exercise.

**To start again:** you need no reset. Cell 6 puts version 1 back at any time.

### Step 1. Install, then find your model

1. Run the install cell.
2. Run the restart cell.
3. In cell 1, type your schema in place of `learner_NN`. Your schema is your part of `course`, the course catalog, such as `learner_07`. The trainer gives you its number.
4. Run cell 1.
5. Run cell 2. It can take two minutes.

You should see, with your number:

```text
Version to roll back to: 1
Your endpoint: learner-07-case-selection
```

If the notebook loses its compute, run these again, in order:

- the install cell
- the restart cell
- cells 1, 2, 3 and 5

Do not run cell 4 again. A cell's number is its `# N.` comment, not the gray number.

Notebook install cell:

```python
%pip install --quiet mlflow scikit-learn
```

Notebook cell after it:

```python
# Restart Python after the install. You do not need to change this cell.
dbutils.library.restartPython()
```

Notebook cell 1:

```python
# 1. Your schema in the course catalog. Type yours in place of learner_NN.
schema = "learner_NN"

import os, sys
sys.path.insert(0, os.getcwd())
assert schema != "learner_NN", "Type your schema."
```

Notebook cell 2:

```python
# 2. The start. You do not need to change this cell. It runs supply.py.
import supply

user = spark.sql("SELECT current_user()").first()[0]
given = supply.supply(spark, schema, f"/Users/{user}/week-05-course-model")
model_name = given["model"]
print("Version to roll back to:", given["last_good"])
print(given["endpoint_line"])
```

### Step 2. Register the retrained model as version 2

> Your second registration becomes version 2. (the day's reading)

1. Run cell 3.

You should see `Registered version 2 of course.learner_07.case_selection_model`, with your number. A second run shows the same line and registers nothing new.

Notebook cell 3:

```python
# 3. Register the retrained model as a new version. You do not need to read this code.
import promote
client, new_version = promote.register_once(model_name, given["run_id"])
print("Registered version", new_version, "of", model_name)
```

### Step 3. Promote: move champion to version 2

> get_score does not change, because it asks for the endpoint by its address and never for a version. (the day's reading)

1. Run cell 4. You should see `champion names version 2. Your endpoint is changing to version 2.`
2. Predict which version your endpoint serves now: 1 or 2. In cell 5, type only the number between the quotes.
3. Run cell 5.

Notebook cell 4:

```python
# 4. Promote: move champion to the new version, then point your endpoint. Run it once.
version = new_version

client.set_registered_model_alias(model_name, "champion", version)
print(promote.point_endpoint(model_name, given["endpoint"]))
```

Notebook cell 5:

```python
# 5. The version your endpoint serves now. Before the first run, type your prediction.
i_expect = ""

print(promote.served(given["endpoint"]))
```

You should see `Your endpoint serves version 1. It is changing to version 2.`

Cell 7 reads your prediction. It accepts only `1`. The reason:

> Databricks says that its serving product "executes a zero-downtime update by keeping the existing configuration running until the new one is ready". So check which version the endpoint serves before you trust a score from version 2. (the day's reading)

If you typed `2`, change it to `1`. Then run cell 5 again.

### Step 4. Read the message, then roll back to version 1

1. In the file list of the Git folder, click `missed-cases.md`. You should see 5 returns that version 2 missed. Each has an empty deduction line, the line of the filed return for deductions.
2. Run cell 5 every two minutes. Stop when it shows `Your endpoint serves version 2. It is not changing.` An endpoint takes one change at a time, so the rollback waits until the promotion ends. The trainer timed one change before class and tells you how long it took.
3. Run cell 6. You should see `champion names version 1. Your endpoint is changing to version 1.`

If cell 6 shows `champion names version 1. Your endpoint is still changing. Run this cell again later.`, do item 2 again. Then run cell 6 again. Run cell 6 before the break after this exercise.

Notebook cell 6:

```python
# 6. Roll back: the same code as cell 4, with version 1.
version = given["last_good"]

client.set_registered_model_alias(model_name, "champion", version)
print(promote.point_endpoint(model_name, given["endpoint"]))
```

### Step 5. Write why on version 2

> You write the reason on version 2, the version you left, so the next person who opens it knows why it is not in use. (the day's reading)

Your reason says three things:

| It says | Why |
|---|---|
| Version 2 is not in use. | The next reader sees that you left it. |
| Which returns it missed, and what they share. | The evidence. Cell 7 looks for `deduction`. |
| Which version is in use now. | Cell 7 looks for `version 1`. |

<details><summary>Stuck? One way to say it</summary>

Version 2 is not in use. It missed 5 returns with an empty deduction line that version 1 selected. champion is back on version 1.

</details>

1. In the left sidebar, click **Catalog**. Catalog Explorer opens, with a tree at the left.
2. In the tree, open `course`.
3. Open your schema.
4. Under **Models**, click `case_selection_model`. Its page lists its versions.
5. Click version 2.
6. Click the pencil icon under **Description**.
7. Type your reason.
8. Click **Save**.

You should see your reason under **Description**. To see the alias, click `case_selection_model` in the tree. On its page, champion is in the row of version 1.

### Step 6. Check, after the break

1. Run cell 5.
2. If it shows `It is changing`, wait two minutes. Then run cell 5 again.
3. When it shows `Your endpoint serves version 1. It is not changing.`, run cell 7.

You should see `Done: champion names version 1, version 2 holds your reason, and your endpoint serves version 1.` Else it shows what you must still do, such as:

```text
Not yet: 2 left.
- Your endpoint is changing to version 1. Run this cell later.
- Version 2 has no reason yet. Step 5.
```

If your endpoint still changes when exercise 2 starts, ask the trainer for the name of the spare endpoint. Exercise 2 uses it in place of yours.

Notebook cell 7:

```python
# 7. Check. You do not need to read this code. It runs check.py, beside this notebook.
import check

print(check.in_notebook(globals()))
```

### Finished early?

Optional: cell 7 does not check it.

> The first step before deploying the new model is to confirm that it performs at least as well as the current production model. (the day's reading)

1. In cell 8, write one sentence: which week 4 measure (precision or recall), counted on which returns, would show the missed cases before the promotion?
2. Run cell 8.

Notebook cell 8:

```python
# 8. Optional: one sentence on the measure that would show the missed cases.
measurement = ""

print(measurement or "Write your sentence between the quotes.")
```

### Afterwards, together

1. Why did `get_score` need no change when the version did?
2. Why write the reason on version 2 and not only tell your team?
3. What would you check before you trust a score after a promotion?

The answer, after you try: [`answers/exercise-01-promote-and-roll-back`](https://github.com/GitRollTraining/irs-bpa-to6-2026-11-02-exercises/tree/main/week-05/day-03/answers/exercise-01-promote-and-roll-back).
