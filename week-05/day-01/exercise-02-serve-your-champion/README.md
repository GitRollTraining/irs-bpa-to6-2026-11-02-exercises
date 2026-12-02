# Exercise 2: Serve your champion version on an endpoint, and note its state until it is ready (we do)

**Goal:** After this exercise, you can create a small serving endpoint for one registered version and read its state until it is ready.

**Scenario:** An examiner has one return open on the case page and needs its score now, while the case is open. You put the version in use on an endpoint of its own, so that a request gets a score at any hour.

**(we do):** you do the steps that the trainer just showed, on your own model.

**AI tool:** none.

**Where you work:** this notebook, `week-05/day-01/exercise-02-serve-your-champion/exercise.ipynb`, in your Git folder of the course in Databricks, and the workspace's **Serving** page. Close each tip, environment version question or Genie Code offer that Databricks shows. They change nothing you need.

**Done when:** The Serving page shows your endpoint, the version it serves, and a ready state. Cell 5 checks it. It prints `Done:` when two things are true. First, cell 3 holds the version number that champion names. Second, your endpoint serves that version, at size Small with scale to zero on, and its state is ready.

**Cells:** a cell's number is the `# N.` comment on its first line. Text cells, the install cell and the restart cell have no number. Do not use the gray number that Databricks shows.

**The day's reading:** today's text on the week page, which the trainer taught from. A quote marked "(the day's reading)" comes from it.

**Optional part:** Finished early? Cell 6 asks one more question.

**What you have:**

- Your schema in the course catalog, `course.learner_NN`, from week 3 (NN is your number).
- `course.returns.model_train`, the course's made-up training set in Unity Catalog.
- `supply.py` and `check.py`, given code beside this notebook. Cell 2 runs `supply.py`. Cell 5 runs `check.py`.
- A spare endpoint that the trainer started before class. The trainer gives you its name if yours does not become ready.

**Start from:** this notebook, pulled today, as the course gives it, attached to the compute the trainer names. Cell 2 makes sure that your model, `course.learner_NN.case_selection_model`, has a version with the alias champion. If no version has it, cell 2 registers the course's model (the model week 4 trained) and gives it champion, so no earlier exercise is needed. New here: an endpoint and its state.

### Before step 1. Pull today's files

**Why:** the course changes exercises between days, and only a pull brings in the current version.

In your Git folder of the course, open the branch menu, then choose **Pull**.

You should see: this exercise's folder, `week-05/day-01/exercise-02-serve-your-champion`, named exactly as in this README, and its notebook, `exercise.ipynb`, in it.

### Step 1. Install, then find your model and your endpoint's name

1. Run the install cell, `%pip install --quiet mlflow scikit-learn`. It installs the libraries that cell 2 uses.
2. Run the restart cell after it. The restart loads the new libraries in place of the older ones.
3. In cell 1, type your schema in place of `learner_NN`, such as `learner_07`.
4. Run cell 1.
5. Run cell 2. It can take a minute.

You should see three lines from cell 2:

1. `Your model: course.learner_07.case_selection_model`, with your number.
2. `The alias champion names version 1`, or another number if your model has more versions.
3. `Name your endpoint: learner-07-case-selection`.

If you attach the notebook again later, for example after the break, do items 1 to 5 again in order. Then run cell 3 again: the restart clears its number, and cell 5 checks it. Your endpoint stays on the Serving page. Your notes in cell 4 start again.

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
sys.path.insert(0, os.getcwd())  # the folder of this notebook, which holds supply.py and check.py
assert schema != "learner_NN", "Type your own schema, such as learner_07, in place of learner_NN."
print("Your schema:", f"course.{schema}")
```

Notebook cell 2:

```python
# 2. Your model and the version champion names. You do not need to change this cell. It runs supply.py.
import supply

user = spark.sql("SELECT current_user()").first()[0]  # your user name in the workspace
given = supply.supply(spark, schema, f"/Users/{user}/week-05-course-model")
print("Your model:", given["model"])
print("The alias champion names version", given["champion"])
print("Name your endpoint:", given["endpoint"])
seen = []  # cell 4 adds each state you note
```

### Step 2. Say which version your endpoint will serve

The form on the Serving page asks for a version number. It does not ask for the alias. The day's reading gives the reason:

> In this training's reading, the alias names the version that code loads, and the endpoint serves the version it was pointed at.

1. In cell 3, type that number between the quotes, as cell 2 printed it.
2. Run cell 3.

You should see `You will serve version 1.`, or the number cell 2 printed. Cell 5 checks this number.

Notebook cell 3:

```python
# 3. The version your endpoint will serve: the number the alias champion names, as cell 2 printed it.
version_to_serve = ""

print(f"You will serve version {version_to_serve}." if version_to_serve else "Type the version number between the quotes.")
```

### Step 3. Create the endpoint on the Serving page

The day's reading gives the steps:

> click Serving in the sidebar, click Create serving endpoint, give the endpoint a name, select the model and the version, select the size of the compute, and say if the endpoint scales to zero.

1. In the workspace's left sidebar, click **Serving**.
2. Click **Create serving endpoint**.
3. In **Name**, type the name cell 2 printed, such as `learner-07-case-selection`. Cell 5 finds your endpoint by this name.
4. Click the **Entity** box. **Entity** is where you choose what the endpoint serves.
5. In the form that opens, select **My models - Unity Catalog**.
6. Select your model, `course.learner_NN.case_selection_model` with your number. The endpoint serves a model that is registered in the catalog.
7. In the box for the version, which shows after you select the model, select the number you typed in cell 3. The endpoint serves the version you select. It does not follow the alias by itself.
8. Under **Compute scale-out**, select **Small**. Scale-out is how many requests the endpoint answers at the same time. Small answers up to 4, enough for you.
9. Select **Scale to zero**. While no request comes, the endpoint scales to zero. The next request then waits while it scales back up.
10. Leave every other setting as the page gives it.
11. Click **Create**.

You should see your endpoint's page, with its state **Not Ready**.

The day's reading says when scale to zero is a good choice and when it is not:

> The class uses scale to zero because a class endpoint is asked a few times in a day.

> Scale to zero is not recommended for production endpoints, as capacity is not guaranteed when scaled to zero.

If **Create** shows a message about a permission, tell the trainer. Then go to "If your endpoint does not become ready", after cell 5.

### Step 4. Note its state until it is ready

1. Run cell 4. It reads your endpoint's state now and adds a line to your notes. The time is in UTC, not your local time. You should see `NOT_READY, update IN_PROGRESS`. The first word is the state. After `update`, `IN_PROGRESS` means Databricks is still making the endpoint; `NOT_UPDATING` means it is done.
2. While you wait, write in the text cell under cell 4: Which application in your work would ask such an endpoint, and when? Cell 5 does not check it.
3. Run cell 4 again every two or three minutes. You should see one more line each time.
4. Stop when the last line shows `READY, update NOT_UPDATING`. In the course's test run, this took about 8 minutes.

Notebook cell 4:

```python
# 4. Your endpoint's state now. Run this cell again every two or three minutes, until it shows READY.
from datetime import datetime, timezone
from databricks.sdk import WorkspaceClient

if "seen" not in globals():
    seen = []  # your notes start again after a restart
endpoint = WorkspaceClient().serving_endpoints.get(given["endpoint"])  # your endpoint, as the workspace holds it
seen.append(f"{datetime.now(timezone.utc):%H:%M} UTC: {endpoint.state.ready.value}, update {endpoint.state.config_update.value}")
print("\n".join(seen))
```

Notebook text cell, under cell 4: Which application in your work would ask such an endpoint, and when?

### Step 5. Check

1. Run cell 5. It prints `Done:`, or `Not yet:` and what is left.
2. If it says that the endpoint is not ready yet, wait a few minutes.
3. Run cell 4 again.
4. Run cell 5 again.

Notebook cell 5:

```python
# 5. Check. You do not need to read this code. It runs check.py, beside this notebook.
import check

print(check.in_notebook(globals()))
```

### If your endpoint does not become ready

Do this if one of these is true: cell 4 still shows `NOT_READY` 15 minutes after you clicked **Create**; cell 4 shows `UPDATE_FAILED`; or **Create** showed a permission message.

1. Tell the trainer.
2. Write down the name of the spare endpoint that the trainer gives you. The spare endpoint serves the same course model, and you send your requests to it in the next exercise.
3. Go on to the section "Afterwards, together", at the end of this exercise. Cell 5 checks only your own endpoint, so it still prints `Not yet:`.

### If a setting is wrong

If cell 5 says to type the version number in cell 3, the wrong setting is in cell 3, not on the endpoint. Type the number that cell 2 printed for champion in cell 3. Run cell 3. Run cell 5.

If cell 5 says that your endpoint serves another model or version, or that its size or scale to zero is wrong, do the steps below. You cannot fix the endpoint in place in this exercise: you delete it and create it again.

1. On the **Serving** page, click your endpoint's name.
2. On your endpoint's page, open the menu at the top right (the three dots).
3. Click **Delete**.
4. Confirm the delete.
5. Do step 3 again, with the setting that cell 5 named.
6. Run cell 4 again until it shows `READY`.

### Finished early?

Optional: cell 5 does not check it.

The day's reading quotes lecture notes on the batch pattern:

> Batch prediction means that you train the models offline, dump the results into a database, then run the rest of the application normally.

1. In cell 6, write one sentence: why would a batch run once a night not do for an examiner working a case?
2. Run cell 6.

Notebook cell 6:

```python
# 6. Optional: one sentence on a batch run once a night.
batch_once_a_night = ""

print(batch_once_a_night or "Write your sentence between the quotes.")
```

### Afterwards, together

1. Why does a request to an endpoint that has scaled to zero wait?
2. Why is scale to zero fine here, not in production?
3. Which application in your work would ask such an endpoint, and when?

The answer, after you try: [`answers/exercise-02-serve-your-champion`](https://github.com/GitRollTraining/irs-bpa-to6-2026-11-02-exercises/tree/main/week-05/day-01/answers/exercise-02-serve-your-champion).
