# Exercise 1: decisions

For the trainer. Exercise 1, "Call your endpoint from Python, and print the status code and the score (we do)", follows the worked example of the same call on the spare endpoint (the day's deck, slide 16; the exercise is slide 17, its debrief slide 18). Modelled on Microsoft Learning's exercise DS-07, "Manage a machine learning model using Azure Databricks" (https://microsoftlearning.github.io/mslearn-databricks/Instructions/Exercises/DS-07-Machine-learning-in-production.html): its "query the endpoint, read the prediction" step only, shape "Follow and confirm"; no proven exercise makes the call from Python (the search of 2026-12-02, in the Domain's `sourcing.md` § Exercises). The check is `check.py` in the exercise folder; cell 4 runs it.

## 1. Cell 1: the endpoint's name

- **The answer.** The learner's endpoint from Monday, `learner-NN-case-selection` with their number (the name day 1's exercise 2 gave it), or the spare endpoint's name.
- **Reason.** The address names the endpoint: "a POST request ... sent to an address of the form `https://<databricks-instance>/serving-endpoints/<endpoint-name>/invocations`" (the day's curated file, § Send one return to the endpoint from Python). Cell 1 builds the rest of the address from the workspace and reads the token by its scope and key; the learner changes only the name.
- **What else the check accepts.** Any name but the placeholder; a wrong name shows as cell 2's 404 (the exercise's "If cell 2 does not print 200").

## 2. Cell 2: the status code, then the score

- **The answer.** Two lines: `200`, then the score, the first value under `predictions`. The workspace run of 2026-12-01 (day 1's exercise 2, decisions.md) returned `{"predictions": ["no"]}` from the course's model, so the score prints as `no`; the open question of whether the served model returns a class or a probability is the program owner's (judgment-calls 2026-12-02 04:20), and no text of this exercise states the score's range.
- **Reason.** "The 200 (OK) status code indicates that the request has succeeded." and "The response from the endpoint contains the output from your model, serialized with JSON, wrapped in a `predictions` key." (the day's curated file, § Send one return to the endpoint from Python). The cell is the curated file's cell, word for word, so the slide (deck slide 15) and the exercise show one call.

## 3. Cell 3: why the status code comes first

- **A good answer.** "A failed call can also send back a JSON body, so only a 200 says that the body holds a score."
- **Reason.** "It should be noted that the success of the call to `r.json()` does **not** indicate the success of the response." and "a server may put error details in a JSON body, which decodes like any other" (the day's curated file, § Send one return to the endpoint from Python; deck slide 14).
- **What else the check accepts.** Any sentence; the check reads only that one is there. The debrief's first question asks it aloud.

## 4. Optional: the call as a function

- **The answer.** The answer notebook's cell 5: cell 2's call under `def get_score(case):`, returning the first value under `predictions`. It prints the score twice. Not checked. It reads no status code; exercise 3 gives the function that does.

## Where it ran

- **Not in Databricks.** No step of this build may act in the course workspace (the standing limit of 2026-12-01). The run in a Databricks notebook, with the class's token in its secret scope, is a trainer gap: the block's Trainer input. The pages behind each step: the request and its response, https://docs.databricks.com/aws/en/machine-learning/model-serving/score-custom-model-endpoints; reading a secret, https://docs.databricks.com/aws/en/security/secrets/; the workspace's address from the SDK, https://databricks-sdk-py.readthedocs.io/en/latest/authentication.html.
- **On the author's computer, 2026-12-02 (UTC),** with a stand-in endpoint (a local HTTP server that answers 200 `{"predictions": ["no"]}` to the right token, 401 to another, 400 to a missing field), stand-ins for `dbutils.secrets.get` and `WorkspaceClient().config.host`, each code cell run in order: the starting notebook stopped at cell 1 (`Type your endpoint's name`), and cell 4 printed `Not yet: 3 left.`; the answer notebook printed `200`, `no`, and cell 4 printed `Done: your call to learner-07-case-selection came back with status code 200, and its score is 'no'.` `commands.sh` printed `Not yet: 3 left.` and the same `Done:` line.
