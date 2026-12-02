# Exercise 1: Register your week 4 model as version 1, and name it champion (we do)

**Goal:** After this exercise, you can register a trained model as a numbered version and name the version in use with the alias champion.

**Scenario:** A reviewer will one day ask which model scored a case. You give the model that week 4 trained a name and a number in the course catalog, and you mark the version in use.

**(we do):** you do the steps that the trainer just showed, on your own model.

**AI tool:** none.

**Where you work:** this notebook, `week-05/day-01/exercise-01-register-your-model/exercise.ipynb`, in your Git folder of the course in Databricks, and the workspace's **Catalog Explorer**. Close each tip, environment version question or Genie Code offer that Databricks shows. They change nothing you need.

**Done when:** Catalog Explorer shows version 1, the alias champion on it, and the link to its run.

**The check:** cell 6. It prints `Done:` when the alias champion names the version that you registered from cell 2's run, and you filled in cells 3 and 5. Cell 6 does not judge your sentences in cell 5. The trainer goes through them with the class.

**Cells:** a cell's number is the `# N.` comment on its first line. Text cells, the install cell and the restart cell have no number. Do not use the gray number that Databricks shows.

**The day's reading:** today's text on the week page, which the trainer taught from. A quote marked "The day's reading says" comes from it.

**Optional part:** Finished early? Cell 7 asks one more question.

**What you have:**

- Your schema in the course catalog, `course.learner_NN`, from week 3 (NN is your number).
- `course.returns.model_train`, the course's made-up training set in Unity Catalog.
- `supply.py` and `check.py`, given code beside this notebook. Cell 2 runs `supply.py`. Cell 6 runs `check.py`.

**Start from:** this notebook, pulled today, as the course gives it, attached to the compute that the trainer names at the start of class. Your week 4 run logged its model without a model signature. The day's reading says why that matters:

> Unity Catalog enforces concrete type definitions for all registered models and will reject models without proper signatures.

A concrete type definition is a stated type for each input, such as number or text. So cell 2 trains the week 4 model again, the same way, and logs it with a signature in a new run of your own. You register that run, not your week 4 run. New here: a version and its alias.

### Before step 1. Pull today's files

**Why:** the course changes exercises between days, and only a pull brings in the current version.

In your Git folder of the course, open the branch menu, then choose **Pull**.

You should see: this exercise's folder, `week-05/day-01/exercise-01-register-your-model`, named exactly as in this README, and its notebook, `exercise.ipynb`, in it.

### Step 1. Install, then get your run

1. Run the install cell, `%pip install --quiet mlflow scikit-learn`. It installs the libraries that cell 2 uses.
2. Run the restart cell after it. The restart loads the new libraries in place of the older ones.
3. In cell 1, type your schema in place of `learner_NN`, such as `learner_07`.
4. Run cell 1.
5. Run cell 2. It can take a minute.

You should see two lines from cell 2:

1. `Your run ID:` and a long string of letters and numbers. A run ID is the name MLflow gives one run.
2. `Your model's name: course.learner_07.case_selection_model`, with your number. It has three parts, catalog, schema and model, as a table name has.

If you attach the notebook again later, do items 1 to 5 again. Cell 2 then gives you the same run as before. Then run cells 3, 5 and 6 again. Cell 3 adds one more version. That is fine: champion still names a version from your run.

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
# 2. Your run: the week 4 model, logged with a signature. You do not need to change this cell. It runs supply.py.
import supply

user = spark.sql("SELECT current_user()").first()[0]  # your user name in the workspace
given = supply.supply(spark, schema, f"/Users/{user}/week-05-course-model")
print("Your run ID:", given["run_id"])
print("Your model's name:", given["model"])
```

### Step 2. Register the model from your run

Cell 3 is the given registration cell. You change only two names in it: the run and the model's name. The day's reading gives the rule for the number:

> When a new model is added to the Model Registry, it is added as version 1.

1. In cell 3, type the run ID that cell 2 printed between the first pair of quotes. Do not use your week 4 run's ID. That run has no signature.
2. Type your model's name, as cell 2 printed it, between the second pair of quotes.
3. Before you run the cell, type the version number that you expect between the third pair of quotes, such as `"3"`.
4. Run cell 3.

You should see `Registered course.learner_07.case_selection_model version 1`, with your number. MLflow also prints two lines of its own about the new version.

If you run cell 3 a second time, the registry adds version 2. That is not an error. Leave `i_expect` as it is. In step 4, use the number that cell 3 printed last.

If cell 3 prints an error about a signature, tell the trainer.

Notebook cell 3:

```python
# 3. Register. Change only the run and the model's name.
run_id = ""         # the run ID that cell 2 printed
model_name = ""     # your model's name, as cell 2 printed it
i_expect = ""       # before you run: the version number you expect

import mlflow
mlflow.set_registry_uri("databricks-uc")  # the registry is Unity Catalog
registered = mlflow.register_model(f"runs:/{run_id}/model", model_name)
print("Registered", model_name, "version", registered.version)
```

### Step 3. Find version 1 in Catalog Explorer

Catalog Explorer is the workspace's page for finding what the catalog holds.

1. In the workspace's left sidebar, click **Catalog**.
2. Open the catalog `course`.
3. Open your schema, `learner_NN` with your number.
4. Click your model, `case_selection_model`. You should see its page, with version 1 in its list of versions.
5. Click version 1. You should see the version's page, with a link to the MLflow run that made it.

The day's reading says of that page:

> This page includes a link to the MLflow source run that created the version.

### Step 4. Give the version the alias champion

An alias is a name that points at the version in use. The day's reading says:

> Model aliases allow you to assign a mutable, named reference to a particular version of a registered model.

Mutable means that it can be changed.

1. In cell 4, type the version number that cell 3 printed, between the quotes.
2. Run cell 4.

You should see `champion now names version 1`. On the model's page in Catalog Explorer, refresh the page. You should see champion beside version 1. The model's page also has **Add alias**, which does the same thing.

Notebook cell 4:

```python
# 4. Give your version the alias champion.
version = ""        # the version number that cell 3 printed

mlflow.MlflowClient().set_registered_model_alias(model_name, "champion", version)
print("champion now names version", version)
```

### Step 5. Say what moving the alias changes

On Wednesday you register a better model as version 2 and move champion to it. The day's reading says what each name does:

> Code that loads the model by its alias follows the alias.

And of the version number: "version 1 stays version 1". The reading also says what the endpoint of the next exercise does:

> In this training's reading, the alias names the version that code loads, and the endpoint serves the version it was pointed at.

1. In cell 5, write one sentence: what changes when champion moves to version 2?
2. Write one sentence: what does not change?
3. Run cell 5.

You should see your two sentences.

Notebook cell 5:

```python
# 5. Champion moves to version 2 on Wednesday. One sentence for each.
what_changes = ""
what_stays = ""

print("Changes:", what_changes or "(empty)")
print("Stays:", what_stays or "(empty)")
```

### Step 6. Check

1. Run cell 6. It prints `Done:`, or `Not yet:` and a list of what to do.
2. If it says `Not yet:`, do the step it names.
3. Run cell 6 again.

Notebook cell 6:

```python
# 6. Check. You do not need to read this code. It runs check.py, beside this notebook.
import check

print(check.in_notebook(globals()))
```

### Finished early?

Optional: cell 6 does not check it.

1. On version 1's page, click the link to its run.
2. On the run's page, find the one metric that cell 2's run recorded, and its value.
3. In cell 7, type them between the quotes, such as `validation_accuracy 0.9`.
4. Run cell 7.

Notebook cell 7:

```python
# 7. Optional: the metric your run recorded, and its value.
metric = ""

print(metric or "Type the metric's name and its value between the quotes.")
```

### Afterwards, together

1. Why does the catalog refuse a model with no signature?
2. Why give the version an alias when it already has a number?
3. Who in your own work would ask which version scored a case?

The answer, after you try: [`answers/exercise-01-register-your-model`](https://github.com/GitRollTraining/irs-bpa-to6-2026-11-02-exercises/tree/main/week-05/day-01/answers/exercise-01-register-your-model).
