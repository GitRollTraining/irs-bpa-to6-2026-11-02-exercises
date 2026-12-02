# Exercise 2: decisions

For the trainer. Exercise 2, "Find where your call reads its token, write the call's contract, then run the given test of it (we do)", follows the worked example of a secret shown by name and another call's contract tested (the day's deck, slide 34; the exercise is slide 35, its debrief slide 36). Modelled on Microsoft Learning's DP-750T00 lab 04, "Secure Unity Catalog objects" (https://microsoftlearning.github.io/DP-750T00-Implement-Data-Engineering-Solutions-using-Azure-Databricks/Instructions/Labs/04-secure-unity-catalog-objects.html): its secret read through a secret scope in a notebook, shape "Follow and confirm"; none found for the contract test. The check is `check.py`; cell 7 runs it.

## 1. Cell 3: the scope and the key

- **The answer.** `scope_name = "course-week-05"`, `key_name = "endpoint-token"`: the two names in cell 1's token line.
- **Reason.** "The code names the scope and the key, and gets the value." and "This is the first cell's given line: the notebook holds two names and no token." (the day's curated file, § Keep the token out of the code; deck slide 24).
- **The names are this build's proposal**, a trainer gap: the trainer makes the scope and the secret before class and confirms the names (the block's Trainer input).

## 2. Cell 4: the token in no cell

- **The answer.** `The token is in 0 cells.`
- **Reason.** "In the exercise you find it, then search the notebook for the token itself, and should find nothing." (the day's curated file, § Keep the token out of the code). The learner does not see the token, so the search is given code: `check.token_cells` reads the notebook as the workspace saved it (Workspace export, https://docs.databricks.com/api/workspace/workspace/export) and counts the cells that hold the token's value. A learner who pasted a token into a cell sees a number above 0 and deletes it.

## 3. Cell 5: the contract

- **The answer.** The twelve fields of `signature.json`, all required; on success, status code 200 and a body with the score under `predictions`.
- **Reason.** "Fields in: The name of each feature the request sends, and which of them are required" and "What comes back on success: Status code 200, and a body with a score" (the day's curated file, § Write down what the call promises, its table). The curated table's third row, the score's range, is left out: the course states no range for the score (judgment-calls 2026-12-02 04:20).
- **What else the check accepts.** The learner's own words, in any order, while every field name, the word `required`, `200`, and `predictions` or `score` are there.

## 4. Cell 6: the given test

- **The answer.** `The test passed.`
- **Reason.** "Each promise about the response becomes one `assert`" (the day's curated file, § Write down what the call promises). The test's two asserts are the contract's two promises about the response: status code 200, and a body with a score. The curated file's own test has a second assert on the score's range; this one checks the status code instead, for the reason in 3, and the deck shows the same two (deck slide 29).
- `check.run_test` stands in for pytest's report in a notebook: on a failure it prints the assert that stopped the test and the response, as "If this assertion fails you will see the return value of the function call" (the day's curated file) describes.

## 5. Optional: a saved response that breaks the contract

- **The answer.** `The test failed at: assert 'predictions' in body`, and the response: status code 200, body `{'outputs': ['no']}`: the score under another name. The day's reading: "A small change to a response field can break a mobile app or a downstream service even when every unit test passes."

## Where it ran

- **Not in Databricks** (the standing limit of 2026-12-01): the trainer gap. The pages behind each step: https://docs.databricks.com/aws/en/security/secrets/ and https://docs.databricks.com/aws/en/security/secrets/secret-scopes (reading a secret by scope and key); https://docs.databricks.com/api/workspace/workspace/export (the notebook's text). Whether the notebook's path is read as `check.notebook_text` reads it is part of the gap.
- **On the author's computer, 2026-12-02 (UTC),** with the stand-ins of exercise 1's decisions.md, and `check.notebook_text` reading the `.ipynb` file: the starting notebook's cell 7 printed `Not yet: 5 left.`; the answer notebook printed `The token is in 0 cells.`, `The test passed.` and cell 7's `Done:` line; cell 8 printed the failure above. `commands.sh` printed `Not yet: 5 left.` and the `Done:` line.
