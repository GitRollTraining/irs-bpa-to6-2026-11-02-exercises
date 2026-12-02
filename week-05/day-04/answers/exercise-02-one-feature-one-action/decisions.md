# Exercise 2: decisions

For the trainer. Exercise 2, "Compare one feature in the replayed batch with the training data, say whether it has drifted, then record your action and why (we do)", follows the worked example of the same comparison (the day's deck, slide 37; the exercise is slide 38, its debrief slide 39). Modelled on the DataTalksClub MLOps Zoomcamp, 2024 cohort, module 5 homework (https://github.com/DataTalksClub/mlops-zoomcamp/blob/main/cohorts/2024/05-monitoring/homework.md): its one numeric read of one column's statistic against a reference, raised to a comparison of two averages and a recorded action. Shape: "Predict, then run", with a record the check reads. The check is `check.py` in the exercise folder; cell 5 runs it.

The numbers below are the stand-in's (`stand_in.py`, made up by the course). In the course workspace the averages are the ones cell 2 prints on the trainer's tables; the check works them out from the tables, so it needs no fixed number.

## 1. Cell 2: the prediction

- **The answer.** `prediction = "close"`. Cell 3 on `wages_amt` then prints a share of about 0.02 (the stand-in: training average 54719.833, batch average 55840.683).
- **Reason.** One feature of twelve was changed on purpose, so a feature named before any comparison is most likely one of the eleven that were not. The run confirms it. The learner predicts first so that the result can surprise them; the step says so.
- **The reading's line.** "One feature in it was changed on purpose." (the day's curated file, § 3. Compare one feature with the training data)
- **What else the check accepts.** `close` or `apart`, in any case: a prediction is not graded for being right (the second cold read: a wrong prediction that the check sent back would be changed after the result, and stop being a prediction). The debrief can ask who predicted apart, and why. The prediction rests only on today's reading (the cold read of 2026-12-02 could not answer the earlier much-or-little question, which rested on a week 4 line about the model's weights).

## 2. Cell 3: the feature that moved

- **The answer.** `feature = "withholding_amt"`. Cell 3 prints `withholding_amt: training average 3797.065, batch average 6195.483`, then `change 2398.418, share of the training average 0.632`.
- **Reason.** `seed_replayed_batch.py` multiplies `withholding_amt` by 1.6 and leaves every other feature as the training rows hold it, so every other share is near 0 (the stand-in: 0.023 or less in size). The share puts amounts in dollars and ratios on one scale; the step's rule leaves no middle: only one feature was changed, so one share stands far from the others, and the eleven others sit near 0 (the second cold read asked for a rule with no middle between near 0 and half).
- **The reading's line.** "The change is 0.09, which is half of the training average. That is a large move for one feature, and you would say that it might have drifted." (§ 3; deck slide 29). The week sets no threshold (§ 4: "You write no threshold this week."); the step uses none.
- **What else the check accepts.** Only the feature whose share is furthest from 0, worked out from the tables. Another feature gets `The two averages of <feature> are close, and close averages say little.`
- **Not the made-up example.** The deck's example is deductions as a share of income, 0.18 against 0.27. The seeded feature is withholding, in dollars, with a share of 0.632.

## 3. Cell 4: the record

- **The answer.** `"feature": "withholding_amt"`, `"training_average": 3797.065`, `"batch_average": 6195.483`, `"change": 2398.418`, `"action": "accept"`, a reason, a name, `"date": "2026-12-10"` (values.json).
- **Reason for accept.** Roll back fits "the trouble started with a version you just promoted": version 1 is the version in use and no new version was promoted after the batch came in. Retrain fits "you have newer data with answers": no true answers exist yet for the batch's returns. Accept fits "the change is small, harmless, or you cannot yet tell": the cause is not yet known. The reason also says what to check next: how the feature is produced, since retraining on a broken feature "teaches the model the broken values".
- **The reading's lines.** The table of three actions and "The written reason is the evidence that the decision was a judgment and not a guess." (§ 4; deck slides 32 and 35). "Ground truth is the true answer: here, whether a selected return really had a problem." (§ 1), the source of the second fact's wording. "Retraining has a condition that is easy to miss. If the drift came from a broken feature and not from changed returns, retraining teaches the model the broken values." (§ 4)
- **What else the check accepts.** Numbers within 0.001 of what cell 3 prints for the averages and 0.01 for the change, with its sign; the action in small or capital letters (`Accept`, `ROLL BACK`); any reason of 8 words or more (its words are not judged: the debrief reads two learners' reasons aloud); any name; a date in the form 2026-12-10. `roll back`, `rollback` and `retrain` each get the line that names the condition they miss.

## 4. Optional: a second feature

- **A good answer.** No: its two averages are close, and that says little, as "if those metrics are similar, there's no guarantee that there's no shift" (§ 3). Not checked.

## Where it ran

- **After the second cold read, 2026-12-02 (UTC):** the prediction is no longer graded for being right, step 3 goes down cell 1's list from its first feature, the rule for the moved feature has no middle, `wages_amt` is explained, the way to start again is given, and the Done line is shorter (`Done: your record names withholding_amt, its change 2398.418, and the action accept.`). The runs below were made again.
- **After the cold read, 2026-12-02 (UTC):** the prediction, the share in cell 3, the step 3 yardstick, the typing of cell 4 and the two facts' words changed; the runs below were made again on the changed files.
- **On the author's computer, 2026-12-02 (UTC), without Databricks:** `run_with_stand_in.py` ran the starting notebook's cells (cell 5: `Not yet: 6 left.`) and this folder's notebook (cell 5: the `Done:` line), with the stand-in for Spark. `commands.sh` printed `Not yet: 6 left.` on `start.json` and the `Done:` line on `values.json`. No table, endpoint or model was used.
- **Not run in the course workspace** (trainer gap 1 in the block): no step of this run touched Databricks.
