# Exercise 3: decisions

For the trainer. Exercise 3, "Score a whole season in batch with Spark MLlib, then compare five returns with your endpoint (we do)", is about 25 minutes of learner work inside a 70-minute block, after the trainer shows the same moves. Its design (the table, the twin, the six cells) was set by the course's operator. Shape: "Predict, then run", with values the check reads. The check is `check.py` in the exercise folder; cell 6 runs it. The day's reading (§ 1 to § 5) does not teach batch scoring or MLlib, so no learner line quotes it; the step texts define each term where it is first used.

The numbers below are the stand-in's (`stand_in.py`, real Spark on the course's made-up season). In the course workspace the check works its numbers out from the tables and from cell 5's printed lines, so it needs no fixed number.

## Before class

- Build the season once: `make_season_returns.write(spark)` in a Databricks cell (the file's docstring gives the cell). It writes `course.returns.season_returns`: 1,000,000 rows, tax years 2020, 2021 and 2022 (one third each, by `id % 3`), labels in 2020 and 2021 only, `withholding_amt` multiplied by 1.6 in 2022. It is Spark alone (`spark.range` and `rand`/`randn` with fixed seeds on 8 fixed partitions); no pandas.
- The label is a logistic formula of the features: `z = -1.2 + 4.0 * (tax - withholding) / tax + 1.5 * deduction_missing + 0.00025 * (other_income - 4000)`, drawn once per return. About 26% of labelled returns are `yes`.
- The class's group needs: read on `course.returns.season_returns`, create table in each `course.learner_NN`, and read on the secret scope `course-week-05` (as exercise 1).

## 1. Cell 2: the prediction

- **The answer.** `expected_rows = 1000000`.
- **Reason.** Cell 3 fits on `labelled` (the 666,667 rows of 2020 and 2021) but scores `rows`, every row of the season. `transform` needs no label, so the 333,333 rows of 2022 are scored too. Learners who expect 666,667 see the difference in cell 3's "Wrote 1000000 rows" line.
- **What else the check accepts.** Any number: a prediction is not graded for being right, as in exercise 2. The step says to read cell 3's code, not step 3's text, which prints the number.

## 2. Cell 3: fit, score, write

- **The answer.** `schema = "learner_07"` (the learner's own), `model = twin.fit(labelled)`, `scored = model.transform(rows)`. The stand-in prints `Fitted in 8.9 seconds.` and `Wrote 1000000 rows to ... in 1.2 seconds.`
- **Reason.** `fit` learns from rows that have a label; `transform` adds a prediction to each row it gets. Spark is lazy: the scoring happens at the write, so the write time includes it.
- **The twin.** `season.make_twin()`: `Pipeline(stages=[StringIndexer(label), VectorAssembler(12 features), StandardScaler(withMean=True, withStd=True), LogisticRegression(), IndexToString(["no", "yes"])])`, the MLlib form of week 4's `make_pipeline(StandardScaler(), LogisticRegression())` (`week-05/day-01/exercise-01-register-your-model/supply.py`).
- **Why `rows` has no label column.** With the label column present, `StringIndexer` must meet the empty labels of 2022: its default stops on them, and `handleInvalid="keep"` adds a third label, which made `LogisticRegression` fit a three-class (multinomial) model, unlike week 4's two-class one. So `season.as_the_model_reads(returns)` gives the features without the label (rows to score), and `as_the_model_reads(returns, label=True)` keeps it for `labelled`. When the label column is missing, the fitted `StringIndexer` is skipped at `transform`. Checked on the stand-in: the fit is two-class, 12 coefficients.
- **What else the check accepts.** Any schema with no `NN` in it; the table must hold exactly the columns `case_id, tax_year, predicted, probability_yes` and as many rows as the season. `model.transform(labelled)` gets `Your table holds 666667 rows, and the season holds 1000000.`
- **No pandas, no `spark_udf`.** Nothing in the exercise folder calls `toPandas` or `mlflow.pyfunc.spark_udf`. In the answer folder, only `stand_in.py` calls `toPandas`, on 1,000 rows, for the stand-in endpoint.

## 3. Cell 4: Spark arithmetic by tax year

- **The answer.** `feature = "withholding_amt"`. The stand-in prints share predicted `yes` 0.180, 0.179 and 0.049 for 2020, 2021 and 2022, averages 3916.208, 3927.161 and 6280.409, and 3921.684 for 2020 and 2021 together. `in_2022`: "In 2022 the average withholding_amt is higher than in 2020 and 2021, by about 0.6 of the 2020 and 2021 average." (6280.409 - 3921.684) / 3921.684 = 0.601.
- **Reason.** `make_season_returns.py` multiplies `withholding_amt` by 1.6 in 2022, so the share is 0.6. The twin's share of `yes` falls in 2022 because higher withholding leaves less tax unpaid, which the label formula ties to `yes`; nobody changed the model (debrief question 1).
- **What else the check accepts.** Any of the twelve features. The sentence must hold a number within 0.1 of the size of the change, its sign left out: `0.6`, `60%`, `60 percent`, or, with the word "times", the ratio `1.6 times`. A number in dollars (2358) gets the line that gives the formula. For a feature that did not move, a number near 0 passes.
- **Optional part.** Another feature, such as `wages_amt`: its averages are close in all three years (only withholding was changed). Not checked.

## 4. Cell 5: five returns, twin against endpoint

- **The answer.** The stand-in prints `5099836: no, no`; `5147350: yes, yes`; `5384920: no, yes`; `5527462: yes, yes`; `5670004: no, yes`; so `agree = 3`. `why`: "The twin is another fit: it learned from the 2020 and 2021 rows of the season with no regularization, while the endpoint serves version 1, which scikit-learn fitted on course.returns.model_train with C=1."
- **The five returns.** Rows of 2022 chosen on the stand-in so that the twin gives two `yes` and three `no`, two of the `no` near one half (0.48 and 0.42), where two fits most often differ. In the workspace the endpoint's labels come from version 1, so the count can differ from 3; the check reads cell 5's printed lines, not a fixed count.
- **Reason.** Three reasons, which step 5 lists: other rows (the season's 2020 and 2021 against `course.returns.model_train`), other defaults (Spark's `regParam` 0, no regularization; scikit-learn's `C=1`, L2), and another version (the endpoint keeps version 1; the twin is a new fit).
- **`no score now`.** A failed call counts as not agreeing; the step and the check's message say so. The step tells the learner to wait a minute for an endpoint that scaled to zero, then to use the spare endpoint.
- **`get_score`: copied, not imported.** `season.py` holds a copy of `get_score` word for word from exercise 1's `supply.py`, with its four names. Importing `../exercise-01-twenty-calls-your-verdict/supply.py` would work in a Git folder too, but it would put a second `supply` on the path beside the notebook's folder and tie this exercise to exercise 1's file. A copy keeps the exercise self-contained; a change to `get_score` in exercise 1 must be copied here.
- **The token.** `dbutils.secrets.get(scope="course-week-05", key="endpoint-token")`, never typed, as exercise 1.
- **What else the check accepts.** `agree` an integer from 0 to 5 equal to the lines with the same two labels; any `why` that is not empty (the operator's rule).

## Where it ran

- **On the author's computer, 2026-12-02 (UTC), without Databricks:** AMD Ryzen 9 5900X (12 cores, 24 threads), 64 GB, Windows 11, Java 21.0.8, Python 3.12, PySpark 3.5.3 in local mode (`local[*]`, 8 shuffle partitions, 4 GB driver). Command, from this folder: `uv run --python 3.12 --with pyspark==3.5.3 --with pandas --with requests --with scikit-learn --with setuptools python run_with_stand_in.py <notebook>` (`setuptools` gives PySpark 3.5's MLlib the `distutils` that Python 3.12 lacks; `requests` and `scikit-learn` are for `season.py` and the stand-in endpoint).
  - Times on the full 1,000,000 rows: generate 5.0 to 5.1 seconds (built and cached in memory); fit 8.9 to 11.0 seconds (666,667 rows); transform and write 1.2 seconds (to memory, see below); cell 4 0.8 seconds; cell 6 0.3 seconds.
  - The learner's notebook, untouched: cell 6 printed `Not yet: 5 left.` The answer notebook: cell 6 printed the `Done:` line. `commands.sh` printed the same two on `start.json` and `values.json`, the facts cell 6 read in those two runs.
  - **What the stand-in changes:** three-part names do not exist locally, so `season.SEASON` and `season.scores_table` point at local view names; `saveAsTable` needs Hadoop's winutils on Windows (it failed: "HADOOP_HOME and hadoop.home.dir are unset"), so the stand-in keeps the scores as a cached, counted temporary view, not a Delta table, and the write time does not include writing files; `dbutils.secrets.get` returns a made-up token; `get_score` returns the label of the week 4 scikit-learn pipeline fitted on 1,000 labelled rows of the season, not an endpoint's.
- **After the cold read, 2026-12-02 (UTC):** each placeholder now appears once in its cell (the test reads `"NN" in ...`), the two lines of step 3 sit at the cell's left edge and the step says to replace each whole line, step 2 no longer sends the learner to step 3's result, step 5 lists its three reasons and says to recount when the lines change, and errors on the schema, the secret and a restart are named. Both runs above were made again on the changed files.
- **Not run in the course workspace (trainer gap):**
  1. That `pyspark.ml` (StringIndexer, StandardScaler with `withMean`, LogisticRegression, `vector_to_array`) runs on the compute the trainer names. On serverless compute, check it before class; if MLlib is refused there, use a classic cluster for this block.
  2. The time on the class's compute, for "It can take a few minutes" in step 3.
  3. That `rand` and `randn` give the same rows there as locally (same seeds, same 8 partitions). If not, the five returns are still rows of 2022, but their twin labels may differ from the numbers above.
  4. That the endpoint returns `yes` or `no` for `predictions[0]`, as `get_score` and the comparison expect.
