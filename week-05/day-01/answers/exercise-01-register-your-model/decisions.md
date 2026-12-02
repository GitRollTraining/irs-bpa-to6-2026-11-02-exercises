# Exercise 1: decisions

For the trainer. Each answer, its reason in plain words, then the line it rests on. Quotes in the
exercise come from the day's curated file, `domains/irs-bpa-to6-serving-the-model/days/day-01/curated.md`
in the Program repository, and the deck, `days/day-01/deck.json` (slide numbers count `slides` from 1).
The exercise is deck slide 21; its debrief is slide 22.

## The answers

| Cell | Answer | Reason | Rests on |
|---|---|---|---|
| 3, `run_id` | the run ID cell 2 printed | the registration copies the model that run logged | curated § 1, "You register with a given cell, and you change only the run and the model name in it." |
| 3, `model_name` | `course.learner_NN.case_selection_model`, with the learner's number | a model is named like a table, catalog.schema.model | curated § 1, "Your week 3 tables are named catalog.schema.table, and your model is named catalog.schema.model." |
| 3, `i_expect` | `1` | a new model's first registration is version 1 | curated § 1, quoting MLflow: "When a new model is added to the Model Registry, it is added as version 1." |
| 4, `version` | `1`, or the number cell 3 printed last | champion must name the version registered from this run | curated § 2, the step list, item 2: "Give version 1 the alias champion, in the given cell or with Add alias on the model's page." |
| 5, `what_changes` | code that loads the model by champion now loads version 2 | the alias is mutable, and code that asks for it follows it | curated § 2, the Databricks quote ("mutable, named reference") and "Code that loads the model by its alias follows the alias." |
| 5, `what_stays` | version 1 stays version 1, with its link to its run; the calling code is not edited | the registry sets the number, and it never points elsewhere | curated § 2, table row "Can it point somewhere else later": "no, version 1 stays version 1 (this training's reading)"; "The caller's code stays as it is." |
| 7 (optional) | `validation_accuracy` and its value (0.955 in the local run) | the run logged the one metric week 4 logged | week 4 day 2 curated, § the run's record: `mlflow.log_metric('validation_accuracy', accuracy)` |

The check (`check.py`) accepts any non-empty sentences in cell 5 and any non-empty number in
`i_expect`; it requires the alias champion to name a version whose source run is the run cell 2 made.
A learner who ran cell 3 twice has version 2 from that run: the check accepts it.

## Why the run comes from cell 2, not from the learner's week 4 run

Self-contained (the exercise SOP, § Self-contained exercises), and week 4's runs cannot be registered:
week 4 day 2's logging cell is `mlflow.sklearn.log_model(model, name='model')` with no signature, and
"Unity Catalog enforces concrete type definitions for all registered models and will reject models
without proper signatures" (curated § 1). So `supply.py` trains the same model (week 4's logistic
regression on the twelve features of `course.returns.model_train`) and logs it with a signature and
its validation accuracy in a new run of the learner's experiment `/Users/<user>/week-05-course-model`,
the experiment exercise 2's `supply.py` uses. Exercise 2's cell 2 finds the champion this exercise set
and changes nothing; with none, it registers its own.

## Where it ran

- 2026-12-02 UTC, locally, not in Databricks (no workspace action is allowed in this run): MLflow 3.18
  with a SQLite registry in place of Unity Catalog, a stand-in `spark` that reads the course tables
  from `week-04/setup/day-01-course-data.py`, the install and restart cells skipped. Start (schema
  typed, cells 1, 2, 6): `Not yet: 5 left.` Answer (every cell): cell 3 `Registered
  course.learner_07.case_selection_model version 1`, cell 4 `champion now names version 1`, cell 6
  `Done: course.learner_07.case_selection_model version 1 comes from your run, and the alias champion
  names it.`, cell 7's run metric `validation_accuracy` 0.955. MLflow also printed
  `Successfully registered model ...` and `Created version '1' ...` under cell 3.
- `values.json` holds that run's facts, with the placeholder schema `learner_NN`.
- Not run in Databricks: trainer gaps, below.

## Trainer gaps

1. The run in the class workspace, as a learner's account: whether a learner may create a model in
   `course.learner_NN` (the tutorial "Register a model in Unity Catalog",
   https://docs.databricks.com/aws/en/getting-started/starter-journey/predictive-analytics/save-model-to-unity-catalog,
   names USE CATALOG, USE SCHEMA and CREATE MODEL), and that `supply.py` runs on the class compute
   (exercise 2's install and restart cells ran there on 2026-12-01).
2. Catalog Explorer's labels and places in step 3 (Catalog in the sidebar; the model under the schema;
   the version's page and its link to the source run), from
   https://docs.databricks.com/aws/en/machine-learning/manage-model-lifecycle/ ("This page includes a link
   to the MLflow source run that created the version"). Proposed: as written; the trainer corrects any
   label that differs.
