# Exercise 3: decisions

For the trainer. Each answer, its reason in plain words, then the line it rests on. Quotes come from
the day's curated file, `domains/irs-bpa-to6-serving-the-model/days/day-01/curated.md` in the Program
repository, and the deck, `days/day-01/deck.json`. The exercise is deck slide 49; its debrief is slide 50.

## The given return

`request.json` is case 138 of the course's made-up returns (tax year 2023, `course.returns.model_test`,
written by `week-04/setup/day-01-course-data.py`), its twelve features in the order of the model's
signature, as `supply.py` of exercises 1 and 2 logs it. It is not case #123, which week 4 followed, so
the exercise says nothing about week 4's number for that case. Values are whole numbers where the
table holds whole numbers; MLflow's scoring server casts them to the signature's double type (local
run below; a pandas frame built directly from them is refused, "Can not safely convert int64 to
float64").

## The answers

| Cell 2 | Answer (local stand-in) | Reason | Rests on |
|---|---|---|---|
| `first_score` | `yes` | the value under `predictions` for the given body; cell 3 asks the endpoint again and compares | curated § 4, "The response is also JSON. It holds the model's output under a key named predictions." |
| `changed_field`, `second_score` | `other_income_amt` to 0: `no` | any field of `columns` is accepted; the score may stay or move | week 4 day 4 curated, opening list: "Push: how far one feature moves one return's score up or down." |
| `i_expect` | `a message` | a model with a signature checks every request | curated § 4, the signature as "a contract"; "If a signature is provided, model inputs are checked at inference and an error is reported if the inputs do not match the signature." |
| `removed_field` | `deduction_to_agi` | the last field, the simplest to delete with its comma | curated § 4, "What you do" item 3 |
| `message` | `Model is missing inputs ['deduction_to_agi'].` (local) | validation fails on a missing required field | curated § 4, MLflow: a required field "Must be present or validation fails" |

Single changes in the local run, from the given body: `other_income_amt` 0 and `deduction_amt` 0 move
the score; `withholding_amt` 8000, `filing_status` 1 and `wages_amt` 60000 leave it as it was. Debrief
question 1 is answered with the learner's own pair of scores and week 4's word push.

The served value is what the endpoint returns; the course calls it the score. Whether week 5 serves
the class or a probability is open (the run's judgment call of 2026-12-02 04:20): no line of the
exercise states its range.

## Where it ran

- 2026-12-02 UTC, locally, not in Databricks (no workspace action is allowed in this run): exercise 1's
  stand-in registry (MLflow 3.18, SQLite) with the course model as champion of
  `course.learner_07.case_selection_model`; a stand-in endpoint that loads the champion and parses each
  body with MLflow's scoring-server parser (`mlflow.pyfunc.scoring_server.infer_and_parse_data`). Start:
  cell 3 `Not yet: 5 left.` Answer: cell 3 `Done: learner-07-case-selection gives yes for the given
  return, no after other_income_amt changed, and a message without deduction_to_agi.`
- The missing-field body raised `MlflowException ... Error: Model is missing inputs ['deduction_to_agi'].`;
  a misspelt field (`wage_amt`) raised `Model is missing inputs ['wages_amt']. Note that there were extra
  inputs: ['wage_amt'].`

## Trainer gaps

1. The message the class's endpoint returns for a missing field (the outline's gap: "the sources do not
   give it"). Proposed: a JSON error whose message ends with MLflow's `Model is missing inputs
   ['deduction_to_agi'].`, as the local run gave; the trainer sends one before class and keeps it.
2. Query endpoint's labels and places (Query endpoint at the top right of the endpoint's page; the
   Browser tab; the request box; Send Request), from
   https://docs.databricks.com/aws/en/machine-learning/model-serving/score-custom-model-endpoints and
   Microsoft Learning's DS-07 ("Query endpoint", "Browser" tab, "Send Request"). Proposed: as written.
