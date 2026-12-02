# Exercise 3: Score a whole season in batch with Spark MLlib, then compare five returns with your endpoint (we do)

**Goal:** After this exercise, you can score a whole season of returns in batch with Spark MLlib, and compare its labels with your endpoint's.

**Scenario:** In production, a whole filing season is scored at once, in batch, on a table far too big for pandas. You fit the course's model again with Spark MLlib, Spark's own library for machine learning, score the season, and compare five returns with your endpoint. The course made up the season's table.

**(we do):** you do what the trainer just showed.

**Where you work:** this notebook, `week-05/day-04/exercise-03-score-a-season-in-batch/exercise.ipynb`, in your Git folder of the course in Databricks.

**Done when:** Cell 6 prints `Done:`.

It checks that cell 2 holds a prediction, that your table holds a score for every return of the season, that cell 4 gives the size of the change, and that your count in cell 5 matches the five lines that cell 5 printed.

**Cells:** a cell's number is the `# N.` comment on its first line. Do not use the gray number that Databricks shows.

**Optional part:** Finished early? Compare a second feature by tax year in cell 4.

**What you have:**

- `course.returns.season_returns`, a made-up filing season: 1,000,000 returns of the tax years 2020, 2021 and 2022, in the columns of `course.returns.model_train`. The returns of 2020 and 2021 have a label, `exam_changed_tax` (`yes` or `no`). The returns of 2022, the new season, have no label yet.
- `season.py` and `check.py`, given code beside this notebook. `season.py` holds the twelve features, the twin (a copy of the course's model, built with Spark MLlib; step 3 says more), and the course's `get_score`, word for word as Tuesday wrote it.
- Your schema in the course catalog, `course.learner_NN` (NN is your number). Cell 3 writes your table of scores in it.
- An endpoint that serves the course's model, version 1: yours, `learner-NN-case-selection`, or the spare endpoint, whose name the trainer writes in the chat.
- The class's token, in a secret: a value that code reads by name. Its scope, `course-week-05`, is the named collection of secrets that holds it. You never type the token.

**Start from:** this notebook, pulled today, as the course gives it, attached to the compute the trainer names. You need nothing from an earlier exercise: cell 3 writes the table that cells 4 and 5 read. To start again, put back `None`, the empty quotes `""`, `learner_NN` and `learner-NN-case-selection` in cells 2 to 5, as this page shows each cell. Then run the cells again from cell 1.

### Before step 1. Pull today's files

**Why:** the course changes exercises between days, and only a pull brings in the current version.

In your Git folder of the course, open the branch menu, then choose **Pull**.

You should see: this exercise's folder, `week-05/day-04/exercise-03-score-a-season-in-batch`, named exactly as in this README, and its notebook, `exercise.ipynb`, in it.

### Step 1. Load the season

The season is a Spark table. Spark keeps its rows spread over the machines of the compute, and works on them where they are. Cell 1 counts the rows of each tax year with `groupBy`, which puts the rows into groups by a column, and `count`. Only the counts come back to the notebook.

1. Run cell 1.

You should see `1000000 returns in course.returns.season_returns`. Then three lines, one for each tax year: 2020 and 2021 have about 333,333 returns each, all with a label, and 2022 has 333,333 returns, 0 with a label. Then the twelve features.

```python
# 1. Load the season. You do not need to change this cell. It runs season.py, beside this notebook.
import os, sys
sys.path.insert(0, os.getcwd())  # the folder of this notebook, which holds season.py and check.py
import season
from pyspark.sql import functions as F

returns = spark.table(season.SEASON)
print(returns.count(), "returns in", season.SEASON)
by_year = returns.groupBy("tax_year").agg(F.count("*").alias("returns"), F.count(season.LABEL).alias("labelled"))
for row in by_year.orderBy("tax_year").collect():
    print(f"{row['tax_year']}: {row['returns']} returns, {row['labelled']} with a label")
print("The twelve features:", ", ".join(season.FEATURES))
```

### Step 2. Predict how many rows cell 3 scores

Cell 3 fits the model on the returns that have a label. Then it scores rows and writes one score for each row it scored. You say what you expect before you look, so that the result can surprise you. Cell 6 checks only that you wrote a number, not that it was right. Do not change it after you see the result.

1. Read the code of cell 3. Do not run it yet.
2. Predict: how many rows will cell 3 score? In cell 2, type a number in place of `None`, with no quotes.
3. Run cell 2.

You should see `You predict that cell 3 scores` and your number.

```python
# 2. Your prediction: how many rows will cell 3 score? Type a number in place of None.
expected_rows = None

print(f"You predict that cell 3 scores {expected_rows} rows." if expected_rows is not None else "Type a number in place of None.")
```

### Step 3. Fit the twin, score the whole season, and write the scores

Week 4 trained the course's model with scikit-learn, on 1,000 rows pulled into pandas. pandas holds every row in the memory of one machine, so it cannot hold a season. Spark MLlib is Spark's own library for machine learning: it fits and scores a model on the rows where they are. `season.make_twin()` builds the twin: the same steps as the week 4 model, in MLlib. It is a pipeline, a list of steps that run in order: the label `no` or `yes` as 0 or 1, the twelve features as one list of numbers, each feature scaled, a logistic regression, and the number back to `no` or `yes`.

Two words of MLlib:

- `fit` learns the model from rows that have a label. Cell 3 gives it `labelled`, the rows of 2020 and 2021.
- `transform` adds a score to each row you give it. It needs no label. Spark scores the rows when cell 3 writes them, so the time to write includes the time to score.

1. In cell 3, type your schema in place of `learner_NN`, such as `learner_07`.
2. In cell 3, replace the line `model = None   # step 3 gives this line` with this line:

```python
model = twin.fit(labelled)
```

3. Replace the line `scored = None  # step 3 gives this line` with this line:

```python
scored = model.transform(rows)
```

4. Run cell 3. It can take a few minutes.

Both lines start at the left edge of the cell, with no spaces before them.

You should see `Fitted in` and a number of seconds. Then `Wrote 1000000 rows to course.learner_07.season_scores in` and a number of seconds, with your number. Each row of the season has a score, 2022 too: `transform` scores every row it gets, with a label or without one.

If cell 3 stops with an error that names your schema, check the number in `schema`: it is your number from week 3. After a restart of the compute, run the cells again from cell 1.

```python
# 3. Fit the twin on the labelled rows, score every row, and write the scores.
schema = "learner_NN"  # your schema, such as learner_07
import time
from pyspark.ml.functions import vector_to_array

rows = season.as_the_model_reads(returns)  # every row, as the model reads it: no label, as a row to score has none
labelled = (season.as_the_model_reads(returns, label=True)
            .filter(F.col(season.LABEL).isNotNull()))  # 2020 and 2021: the rows with a label, to fit on
twin = season.make_twin()

start = time.time()
model = None   # step 3 gives this line
fitted_seconds = round(time.time() - start, 1)
scored = None  # step 3 gives this line

if "NN" in schema:
    print("Type your own schema, such as learner_07, in the first line of this cell.")
elif model is None or scored is None:
    print("Type the two lines of step 3 in place of None.")
else:
    scores = scored.select("case_id", "tax_year", "predicted",
                           vector_to_array("probability")[1].alias("probability_yes"))  # the model's chance of yes
    start = time.time()
    scores.write.mode("overwrite").option("overwriteSchema", "true").saveAsTable(season.scores_table(schema))
    written = spark.table(season.scores_table(schema)).count()
    print(f"Fitted in {fitted_seconds} seconds.")
    print(f"Wrote {written} rows to {season.scores_table(schema)} in {round(time.time() - start, 1)} seconds.")
```

### Step 4. Compare the tax years with Spark

`groupBy` puts the rows into groups by tax year, and `agg` works out one value for each group, such as an average, on the machines that hold the rows. Cell 4 does this for two things: the share of returns that the twin predicted `yes`, and the average of one feature. `withholding_amt` is the tax already taken from the pay during the year, in dollars ("amt" means amount).

1. In cell 4, type `withholding_amt` between the quotes after `feature =`.
2. Run cell 4.

You should see three lines, one for each tax year, each with the share predicted `yes` and the average of `withholding_amt`. Then one line with the average of 2020 and 2021 together.

3. Work out the size of the change: the 2022 average minus the 2020 and 2021 average, divided by the 2020 and 2021 average. An example with made-up numbers: from 5,000 to 6,000 is 1,000 divided by 5,000, which is 0.2.
4. In `in_2022`, write one sentence: whether 2022 differs from 2020 and 2021, and the size of the change, such as `0.2` or `20%`.
5. Run cell 4 again.

You should see your sentence printed under the four lines.

<details><summary>Stuck? One way to say it</summary>

In 2022 the average withholding_amt is higher than in 2020 and 2021, by about N of the 2020 and 2021 average. (Put your number in place of N.)

</details>

```python
# 4. Compare the tax years, with Spark on the whole season. Type a feature between the quotes.
feature = ""

if feature not in season.FEATURES:
    print("Type one feature from cell 1's list between the quotes, such as withholding_amt.")
else:
    yes_share = (spark.table(season.scores_table(schema)).groupBy("tax_year")
                 .agg(F.avg((F.col("predicted") == "yes").cast("double")).alias("share_yes")))
    averages = rows.groupBy("tax_year").agg(F.avg(feature).alias("average"))
    for row in yes_share.join(averages, "tax_year").orderBy("tax_year").collect():
        print(f"{row['tax_year']}: share predicted yes {row['share_yes']:.3f}, average {feature} {row['average']:.3f}")
    before = rows.filter(F.col("tax_year") < season.NEW_SEASON).agg(F.avg(feature)).first()[0]
    print(f"2020 and 2021 together: average {feature} {before:.3f}")

# Your sentence: does 2022 differ, and by about how much?
in_2022 = ""
print(in_2022 or "Write your sentence between the quotes in in_2022. Then run this cell again.")
```

### Step 5. Compare five returns with your endpoint

The twin and your endpoint follow the same steps, but they are two fits. Three reasons why they can give two labels for one return:

1. **Other rows.** The twin is fitted on the 2020 and 2021 rows of the season. The endpoint's model was fitted in week 4, with scikit-learn, on the rows of `course.returns.model_train`.
2. **Other defaults.** Regularization is a penalty that keeps a model's weights small. Spark's `LogisticRegression` uses none by default (its setting `regParam` is 0). scikit-learn's uses some by default (its settings `C=1` and L2).
3. **Another version.** The endpoint serves version 1, which stays as it is. The twin is a new fit that you made in cell 3.

A return whose chance of `yes` is near one half can get `yes` from one model and `no` from the other. Cell 5 sends five returns of 2022 to your endpoint with `get_score` and puts the twin's label beside each answer. The token comes from the secret: you never type it.

1. In cell 5, type your endpoint's name in place of `learner-NN-case-selection`, such as `learner-07-case-selection`. If the **Serving** page does not show your endpoint's state as **Ready**, type the spare endpoint's name from the chat.
2. Run cell 5.

You should see five lines, such as `case 5099836: twin no, endpoint no`. An endpoint label is `yes`, `no`, or `no score now` when the call failed.

If all five show `no score now`, the endpoint can be waking from scale to zero: an endpoint with no calls for a while stops, and starts again at the next call. Wait one minute, then run cell 5 again. After three tries, type the spare endpoint's name and run cell 5 again.

3. Count the returns whose two labels are the same. A return with `no score now` does not agree, as the endpoint gave no label for it.
4. Type your count in place of the `None` after `agree =`, with no quotes.
5. In `why`, write one sentence: why can the twin and the endpoint give two labels for one return? Name one of the three reasons above.
6. Run cell 5 again.

You should see the five lines again, then your count and your sentence. Cell 5 calls the endpoint again on each run. If the five lines changed, count again and change `agree`.

If cell 5 stops with an error about the secret, tell the trainer: the trainer gives the class's group the right to read it.

```python
# 5. Compare five returns of 2022: the twin's label and your endpoint's label.
endpoint_name = "learner-NN-case-selection"

if "NN" in endpoint_name:
    print("Type your endpoint's name in the first line of this cell.")
    compared = []
else:
    token = dbutils.secrets.get(scope="course-week-05", key="endpoint-token")  # the class's token, never typed
    host = spark.conf.get("spark.databricks.workspaceUrl")                    # this workspace's address
    compared = season.compare(spark, schema, endpoint_name, host, token)
    for row in compared:
        print(f"case {row['case_id']}: twin {row['twin']}, endpoint {row['endpoint']}")

# Your count and your sentence.
agree = None  # how many of the five have the same label from both, 0 to 5
why = ""
print("Agree:", agree, "|", why or "Write one sentence between the quotes in why.")
```

### Step 6. Check

1. Run cell 6. It prints `Done:`, or `Not yet:` and what is left.
2. Change what it names.
3. Run the cell you changed.
4. Run cell 6 again.

```python
# 6. Check. You do not need to read this code. It runs check.py, beside this notebook.
import check

print(check.in_notebook(globals()))
```

### Finished early?

1. In cell 4, type a feature other than `withholding_amt`, such as `wages_amt`.
2. Run cell 4.

Does its average differ between 2022 and the two years before? You do not need to run cell 6 again.

### Afterwards, together

1. Nobody changed the twin between 2021 and 2022. Why does its share of `yes` change in 2022?
2. What would happen to cell 3 if it first pulled the whole season into pandas?
3. The twin and the endpoint follow the same steps. Why is that not enough for them to agree on every return?

The answer, after you try: [`answers/exercise-03-score-a-season-in-batch`](https://github.com/GitRollTraining/irs-bpa-to6-2026-11-02-exercises/tree/main/week-05/day-04/answers/exercise-03-score-a-season-in-batch).
