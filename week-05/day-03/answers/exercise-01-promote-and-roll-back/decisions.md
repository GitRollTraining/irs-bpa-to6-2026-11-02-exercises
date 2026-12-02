# Exercise 1: decisions

For the trainer. Exercise 1, "Register version 2, move the champion alias to it, then roll back to version 1 and record why (we do)", follows the worked example of the same steps (the day's deck, slide 22; the exercise is slide 23, its debrief slide 24). No proven exercise was found for an alias promotion and rollback (the day's proven-exercise search, 2026-12-01); the shape is "Follow and confirm", with one prediction. The check is `check.py` in the exercise folder; cell 7 runs it.

## 1. The start: cell 2

- **The answer.** Cell 2 prints `Version to roll back to: 1` and the endpoint's name, `learner-NN-case-selection` with the learner's number.
- **Reason.** The exercise needs version 1 with champion, a retrained model to register and an endpoint. A learner with Monday's model and endpoint keeps them. A learner without them gets them from `supply.py`: the course's model (week 4's logistic regression on its twelve features) as version 1 with champion, and an endpoint that serves it (Small, scale to zero, about 8 minutes to become ready, as day 1's workspace run measured). The retrained model is week 4's model trained again with one feature added, `withholding_to_tax` (withholding divided by total tax, 0 where there is no tax), logged with a signature in a run named `retrained-for-week-05-day-03`. A trainer who prepared another retrained model gives it that run name in the learner's experiment, and cell 2 uses it.
- **The reading's line.** "You register the retrained model that the trainer prepared." (the day's curated file, § Promote version 2 by moving the champion alias)

## 2. Cell 3: register version 2

- **The answer.** `Registered version 2 of course.learner_NN.case_selection_model`. A learner whose model had more versions sees a higher number; the check uses that number. A second run of cell 3 registers nothing (it looks for a version from the retrained run first).
- **The reading's line.** "Your second registration becomes version 2. At this point version 2 exists and nothing uses it." (§ Promote version 2 by moving the champion alias; deck slide 14)

## 3. Cells 4 and 5: the promotion, and the prediction

- **The answer.** Cell 4 prints `champion names version 2. Your endpoint is changing to version 2. It takes some minutes.` Cell 5: `i_expect = "1"`; it prints `Your endpoint serves version 1. It is changing to version 2.`
- **Reason.** Cell 4 moves the alias, then points the endpoint at the version champion names (`promote.point_endpoint`, an `update_config` with one served entity). While the new configuration is made, the old one keeps serving, so right after cell 4 the alias names 2 and the endpoint serves 1. The prediction is the block's hint: "Which version does the endpoint serve now, not which one does the alias name?"
- **The reading's lines.** "In class, one given cell is that step: it moves the alias, then points the endpoint at the version the alias names. get_score does not change, because it asks for the endpoint by its address and never for a version." and the zero-downtime sentence (§ Promote version 2 by moving the champion alias; deck slides 13 to 15).
- **What else the check accepts.** Only `1`, with or without spaces around it; step 3 says so and gives the reason. `2` or nothing gives `In cell 5, type the version that your endpoint serves right after cell 4. Step 3.`

## 4. Cell 6: the rollback

- **The answer.** After cell 5 shows `Your endpoint serves version 2. It is not changing.`, cell 6 prints `champion names version 1. Your endpoint is changing to version 1. It takes some minutes.`
- **Reason.** An endpoint takes no second update while one is in progress (the vendor's page: "While there is an update in progress, another update cannot be made."). So `point_endpoint` changes nothing on a busy endpoint and says to run the cell again; the alias still moves. The day plan starts the rollback before the break and checks the served version after it.
- **The reading's line.** "You run the same given cell with version 1: the alias champion moves back, and the endpoint is pointed at the version the alias names." (§ Roll back to the last good version; deck slide 18)

## 5. The reason on version 2

- **The answer.** In Catalog Explorer, version 2's Description: "Version 2 is not in use. The case review team found that it missed 5 returns with an empty deduction line that version 1 selected. champion is back on version 1, and the endpoint serves version 1."
- **Reason.** The reason goes on the version left, for the next person who opens it. Its three parts follow the deck's filled example (which version, what was seen, what was done). The evidence is the made-up message `missed-cases.md`: all 5 missed returns have an empty deduction line.
- **The reading's lines.** "You can include a text description for any model or model version in Unity Catalog." and "You write the reason on version 2, the version you left, so the next person who opens it knows why it is not in use." (§ Roll back to the last good version; deck slides 19 and 20)
- **What else the check accepts.** Any wording that names the version back in use (`version 1` or `v1`) and the word `deduction`. It does not judge the rest.

## 6. Optional: the measurement

- **A good answer.** "Recall on the returns with an empty deduction line, for version 1 and version 2 on the same test cases." The question names week 4's measures, so the learner picks recall (missed cases are false negatives) and the returns the message names. Not checked. The reading's line: "The first step before deploying the new model is to confirm that it performs at least as well as the current production model." (§ Promote version 2 by moving the champion alias)

## Debrief, what to listen for

1. `get_score` asks for the endpoint by its address, never a version; the alias and the endpoint did the changing.
2. The next person who opens version 2 reads why it is not in use, and does not promote it again by mistake.
3. Which version the endpoint serves, not which one the alias names, because the endpoint does not switch at once.

## Where it ran

- **Not in Databricks.** No workspace call was made for this exercise (the run's limits). The run where it is taught is a trainer gap (the block's Trainer input).
- **On the author's computer, 2026-12-02 (UTC), with stand-ins:** the notebook's cells ran in a Jupyter kernel (nbclient), with a stand-in `mlflow` and a stand-in `databricks.sdk` that keep the registry and the endpoint in a file, and a stand-in `spark` with a small made-up table, so `supply.py` trained both models for real. The install cell was not run. Three starts: Monday's model and endpoint; nothing from Monday (cell 2 registered version 1 and made the endpoint); cell 6 run before the promotion finished (it moved champion, left the endpoint, and said to run it again). Each ended in `Done:` after the reason was written and the endpoint's update finished. A second run of cell 3 registered nothing.
- **After cold read 1, 2026-12-02 (UTC):** the text was changed (where the notebook is opened and pulled, what the learner changes, the prediction's accepted answer and reason, no reset needed, the spare endpoint, the update's time left to the trainer, outputs shown whole, Catalog Explorer's tree in words, shorter check lines). The three starts ran again by nbclient and each reached `Done:`. Reading count with one `Not yet:` round: 1,458, 1,471 and 1,487 words.
- **After cold read 2, 2026-12-02 (UTC):** the prediction's accepted answer and its reason moved after cell 5's run; the folded example reason no longer says the endpoint serves version 1 while it still changes; step 4 says why the rollback waits (an endpoint takes one change at a time); cell 3 registers through `promote.register_once` and says it need not be read; the compute menu, the deduction line and the catalog `course` are explained at first use; cell 6's busy line and the `Not yet:` lines are shown whole. The three starts ran again by nbclient and each reached `Done:`. Reading count: 1,469, 1,482 and 1,484 words with one `Not yet:` round; the early-rollback path with two rounds is 1,516.
- **`commands.sh`** printed `Not yet: 2 left.` on the start and `Done:` on `values.json`, on Python 3.10 and 3.12.
