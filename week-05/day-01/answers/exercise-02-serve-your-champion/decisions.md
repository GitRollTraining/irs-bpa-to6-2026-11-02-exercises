# Exercise 2: decisions

For the trainer. Exercise 2, "Serve your champion version on an endpoint, and note its state until it is ready (we do)", follows the worked example of the same steps on the Serving page (the day's deck, slide 34; the exercise is slide 35, its debrief slide 36). Modelled on Microsoft Learning's exercise DS-07, "Manage a machine learning model using Azure Databricks" (https://microsoftlearning.github.io/mslearn-databricks/Instructions/Exercises/DS-07-Machine-learning-in-production.html): its register-then-serve steps only, shape "Follow and confirm". The check is `check.py` in the exercise folder; cell 5 runs it.

## 1. The start: a champion version for every learner

- **The answer.** Cell 2 prints `The alias champion names version 1` and the endpoint's name, `learner-NN-case-selection` with the learner's number.
- **Reason.** The exercise needs a registered version with the alias champion. A learner who did exercise 1 has one, and cell 2 leaves it. A learner who did not gets the course's model, registered by `supply.py`, so no earlier exercise is needed. Week 4's own runs logged their models with no signature (week 4 day 2, exercise 3: "Model logged without a signature"), and Unity Catalog refuses such a model, so `supply.py` logs the course's model with one.
- **The reading's line.** "A model must be logged with a model signature, or the catalog refuses it" (the day's curated file, § 1, Register the model as a numbered version).

## 2. Cell 3: the version the endpoint serves

- **The answer.** `version_to_serve = "1"`: the number cell 2 printed for champion.
- **Reason.** The Serving page asks for a model and a version number; it has no place for the alias. The endpoint serves the version it is pointed at and does not follow the alias by itself, so the learner looks up the number champion names and selects it.
- **The reading's lines.** "When you create an endpoint, the step reads: "Select which model and model version you want to serve."" and "In this training's reading, the alias names the version that code loads, and the endpoint serves the version it was pointed at." (the day's curated file, § 2, Name the version in use with an alias)
- **What else the check accepts.** The number with spaces around it. A number other than champion's, or none, gives `In cell 3, type the version number that cell 2 printed for champion.`

## 3. The endpoint's settings

- **The answer.** Name: the name cell 2 printed. Entity: My models - Unity Catalog, `course.learner_NN.case_selection_model`. Version: 1. Compute scale-out: Small. Scale to zero: on. Every other setting as the page gives it (compute type CPU, which the learner no longer decides: the cold read of 2026-12-02 could not say its reason back).
- **Reason, in the learner's words.** Name: cell 5 finds the endpoint by it. Entity: the endpoint serves a registered model. Version: the endpoint does not follow the alias by itself. Small: it answers up to 4 requests at the same time (the vendor's page: Small, 0 to 4 concurrent requests), enough for one learner. Scale to zero: while no request comes, the endpoint scales to zero; the next request waits while it scales back up, a cold start (the vendor's page: "Specify if the endpoint should scale to zero when not in use"; it does not say the endpoint then runs no compute). Fine for a class endpoint asked a few times a day; Databricks advises against it for production because capacity is not guaranteed.
- **The reading's lines.** "The steps on the Databricks page are: click Serving in the sidebar, click Create serving endpoint, give the endpoint a name, select the model and the version, select the size of the compute, and say if the endpoint scales to zero." and "The class uses scale to zero because a class endpoint is asked a few times in a day." (the day's curated file, § 3, Serve one version on an endpoint)
- **What else the check accepts.** The check reads the endpoint's served model, version, size (`Small`, in any case) and scale to zero from the workspace. While the endpoint is being created, it reads them from the pending configuration, so a wrong setting is named before the endpoint is ready. Another model, version, size or scale to zero off: the check names it and says to delete and create the endpoint again.

## 4. Cell 4: its state until it is ready

- **The answer.** Lines such as `21:00 UTC: NOT_READY, update IN_PROGRESS`, one for each run of cell 4, and last `READY, update NOT_UPDATING`. After a restart, cell 4 starts its notes again (it no longer stops when `seen` is missing; cells 1 and 2 are run again first).
- **Reason.** "After you click Create, the page shows the endpoint's state as Not Ready." (the day's curated file, § 3) The workspace's state has two parts: `ready` (NOT_READY, then READY) and `config_update` (IN_PROGRESS while the endpoint is made, then NOT_UPDATING).
- **The text cell.** Not checked. It asks "Which application in your work would ask such an endpoint, and when?", the third question after the exercise. A good answer names an application and a moment, such as: "The case workbench's case page asks it when an examiner opens a case, for the score of that one return."
- **Not ready, or failed.** 15 minutes after Create is this exercise's limit, about twice the 8 minutes of the course's run; `UPDATE_FAILED` or a permission message also sends the learner to the trainer, who names the spare endpoint. Cell 5 then still prints `Not yet:`; the learner goes on to the questions.
- **A wrong setting.** Deleted and created again (the exercise's "If a setting is wrong"); `check.py` names that section. The menu's place is trainer gap 2 in the block.

## 5. Optional: a batch run once a night

- **A good answer.** "A batch run once a night scores only the returns it had last night, so a return that came in today has no score when the examiner opens its case." The reading's line: "Users do not get the most up-to-date predictions." (the day's curated file, § 3) Not checked.

## Where it ran

- **After the cold read, 2026-12-02:** the text, cell 4 (notes start again after a restart) and `check.py` (a failed endpoint; messages point to the two recovery sections) changed. Not run in Databricks again (no workspace call in that pass); `commands.sh` ran on the author's computer.

- **In the course's Databricks workspace, 2026-12-01 (UTC),** as an administrator's account, not a learner's, under test names (schema `zz_week5_exercise_test`, endpoint `zz-week5-exercise-test-case-selection`), each deleted after the run. The notebook's cells ran as one-time jobs on serverless compute, environment version 4.
  - The install cell and the restart are needed there: without them, cell 2 stopped on `ModuleNotFoundError: No module named 'mlflow'`; with the install and no restart, it stopped on `ImportError: cannot import name 'Sentinel' from 'typing_extensions'` (environment version 1).
  - Cell 2, with no model yet: it registered the course's model as version 1 with the alias champion in about a minute. Run again: `made` false, nothing changed.
  - The endpoint was created by the REST API with the settings of step 3 (Small, CPU, scale to zero on, version 1) at 20:56:46 UTC. Its state: `NOT_READY`, update `IN_PROGRESS` ("Creating resources for served entity.", then from 21:01 "Deploying served entities."), then `READY`, `NOT_UPDATING` at 21:05:01 UTC: about 8 minutes.
  - The starting notebook (cell 3 empty), at 20:58 while the endpoint was being created: cell 4 printed `20:58 UTC: NOT_READY, update IN_PROGRESS`; cell 5 printed `Not yet: 2 left.` (the version in cell 3; not ready yet).
  - The answer notebook (cell 3 `"1"`), at 21:05: cell 4 printed `21:05 UTC: READY, update NOT_UPDATING`; cell 5 printed `Done: zz-week5-exercise-test-case-selection serves course.zz_week5_exercise_test.case_selection_model version 1, the version champion names, on a Small endpoint with scale to zero on, and it is ready.`
  - One request sent to it (for block 3, not this exercise) returned `{"predictions": ["no"]}`: the served model returns its label, `yes` or `no`, not a number between 0 and 1.
- **On the author's computer, without Databricks:** `commands.sh` printed `Not yet: 2 left.` on the start and the `Done:` line on `values.json`.
