# Exercise 2: Find where your call reads its token, write the call's contract, then run the given test of it (we do)

**Goal:** After this exercise, you can show that your call's token comes from a secret, and write the call's contract and test it.

**Scenario:** Your notebook will be shared, and its call will move into an application. First you check that no cell holds the token. Then you write down what the call promises, so that a change that breaks it fails a test.

**(we do):** you do the steps that the trainer just showed, on your own endpoint.

**AI tool:** none.

**Where you work:** this notebook, `week-05/day-02/exercise-02-token-and-contract/exercise.ipynb`, in your Git folder of the course in Databricks, attached to the compute the trainer names. Close each tip, environment version question or Genie Code offer that Databricks shows. They change nothing you need.

**Done when:** No cell holds the token, your contract is in cell 5, and the test passes.

**The check:** Cell 7 prints `Done:` when five things are true: cell 2's call came back with 200; cell 3 holds the scope and the key that cell 1 reads the token from; cell 4 finds the token in no cell; cell 5 holds your contract; and cell 6's test passed.

**Cells:** a cell's number is the `# N.` comment on its first line. Text cells have no number. Do not use the gray number that Databricks shows.

**The day's reading:** today's text on the course's week page, linked from today's Classroom post; the trainer taught from it. A quote marked "(the day's reading)" comes from it.

**Optional part:** Finished early? Cell 8 runs the test on a saved response that breaks the contract.

**What you have:**

- `request.json`, beside this notebook: one return that the course made up, in Monday's form. Cell 1 reads it.
- `signature.json`, beside this notebook: the inputs of the course's model, as its signature lists them, and which are required.
- `saved_responses.py`, beside this notebook: one response that the course saved, which breaks the contract. Cell 8 uses it.
- `check.py`, given code beside this notebook. Cells 4, 6 and 7 use it.
- A serving endpoint: your own, or the trainer's spare endpoint. The class's token, in a secret that the trainer made before class.

**Start from:** this notebook as the course gives it. No earlier exercise is needed: cells 1 and 2 make the call again. New here: a secret and a contract.

### Step 1. Type your endpoint's name, then run the setup

1. In cell 1, type your endpoint's name in place of `learner-NN-case-selection`, such as `learner-07-case-selection` (NN is your number in the course, as in your schema `course.learner_NN`). It is your serving endpoint's name, as the **Serving** page shows it. If you have none, type the name of the spare endpoint that the trainer gives you: it serves the same course model, so you do not need an earlier exercise.
2. Run cell 1.

You should see `Your endpoint's address:` and an address that ends with your endpoint's name and `/invocations`. Cell 1 also reads the token, the proof of who is calling, from a secret: the place Databricks keeps it. It does not print it.

Notebook cell 1:

```python
# 1. Your endpoint's name. Type yours in place of learner-NN-case-selection.
endpoint_name = "learner-NN-case-selection"

# You do not need to change the lines below.
import json, os, sys
import requests
from databricks.sdk import WorkspaceClient  # Databricks' helper that knows your workspace's address

sys.path.insert(0, os.getcwd())  # the folder of this notebook, which holds check.py and request.json
assert endpoint_name != "learner-NN-case-selection", "Type your endpoint's name, such as learner-07-case-selection."
host = WorkspaceClient().config.host  # your workspace's address
ENDPOINT_URL = f"{host}/serving-endpoints/{endpoint_name}/invocations"
token = dbutils.secrets.get(scope="course-week-05", key="endpoint-token")  # the token, read from a secret
given = json.load(open("request.json", encoding="utf-8"))["dataframe_split"]  # one made-up return
COLUMNS = given["columns"]  # the column names, in the order of the model's signature
case = given["data"][0]     # one return's values, in that order
print("Your endpoint's address:", ENDPOINT_URL)
```

### Step 2. Make the call

1. Run cell 2. It is the call the trainer showed in the first block.

You should see `200`, then the score. If cell 2 prints another code, tell the trainer. The trainer gives you the spare endpoint's name. Type it in cell 1, then run cells 1 and 2 again.

Notebook cell 2:

```python
# 2. Send one return to your endpoint. You do not need to change this cell.
r = requests.post(
    ENDPOINT_URL,
    headers={'Authorization': f'Bearer {token}'},  # the token, in the course's form
    json={'dataframe_split': {'columns': COLUMNS, 'data': [case]}},
)
print(r.status_code)
if r.status_code == 200:
    print(r.json()['predictions'][0])
```

### Step 3. Find where the call reads its token

The day's reading: "The code names the scope and the key, and gets the value." A scope is a named collection of secrets. The key is the name of one secret in it.

1. In cell 1, find the line that starts with `token =`.
2. In cell 3, type the scope's name and the key's name from that line. Type each name between the quotes that cell 3 already has, without quotes of its own.
3. Run cell 3.

You should see `The token is read from scope ..., key ...`, with the two names.

Notebook cell 3:

```python
# 3. The two names in cell 1's token line.
scope_name = ""
key_name = ""

print(f"The token is read from scope {scope_name}, key {key_name}." if scope_name and key_name else "Type the two names between the quotes.")
```

### Step 4. Search the notebook for the token

1. Run cell 4. It reads this notebook as Databricks saved it, and counts the cells that hold the token itself.

You should see `The token is in 0 cells.` If you see a number above 0, a token was pasted into a cell. Delete it from that cell. Wait a few seconds while Databricks saves the notebook. Then run cell 4 again. A token pasted into a cell goes wherever the notebook goes: shared, exported or committed.

Notebook cell 4:

```python
# 4. Search this notebook for the token. You do not need to read this code. It runs check.py.
import check

token_cells = check.token_cells(token, globals())
print(f"The token is in {token_cells} cells.")
```

### Step 5. Write the call's contract

The day's reading: "A contract is the written list of what goes into the call and what comes back." Today's contract has two parts:

| Part | What the contract says |
|---|---|
| Fields in | The name of each feature the request sends, and which of them are required |
| What comes back on success | Status code 200, and a body with a score |

1. Open `signature.json`, beside this notebook, in the file browser on the left. It lists each input of the model and says whether it is required. (`double` is its type, a number with decimals; the contract does not need it.)
2. In cell 5, write the two parts in your own words, on the empty line between the two lines of three quotes. Cell 5 holds your contract as text.
3. In the first part, name each of the twelve fields as `signature.json` spells it: cell 7 looks for each name. Say which are required.
4. In the second part, name the status code, and where the score is in the body.
The day's reading also lists a line on the score's values. Today's contract and its test leave that line out.
5. Run cell 5.

You should see your contract printed back.

Notebook cell 5:

```python
# 5. Your contract, in your own words, between the triple quotes.
contract = """

"""

print(contract.strip() or "Write your contract between the triple quotes.")
```

### Step 6. Run the given test

Each promise about the response becomes one `assert`: "the Python statement that stops with an error when a condition is false" (the day's reading).

1. Read the two asserts in cell 6. The first checks the status code. The second checks that the body has the key `predictions`, where the score sits.
2. Run cell 6.

You should see `The test passed.` If it failed, cell 6 shows the assert that stopped it and the response. Then run cell 2 again. Last, run cell 6 again. If it fails again, tell the trainer.

Notebook cell 6:

```python
# 6. The given test of the contract. You do not need to change this cell.
def test_score_contract():
    assert r.status_code == 200
    body = r.json()
    assert 'predictions' in body

test_result = check.run_test(test_score_contract, r)
```

### Step 7. Check

1. Run cell 7. It prints `Done:`, or `Not yet:` and what is left.

Notebook cell 7:

```python
# 7. Check. You do not need to read this code. It runs check.py, beside this notebook.
print(check.in_notebook(globals()))
```

### Finished early?

Optional: cell 7 does not check it.

The day's reading: "A small change to a response field can break a mobile app or a downstream service even when every unit test passes."

1. Run cell 8. It runs the same test on a saved response: status code 200, and the score under another name.
2. Read which assert stopped the test, and what the response held.
3. Run cell 2 again. Then `r` is your own call again.

You should see `The test failed` and the second assert.

Notebook cell 8:

```python
# 8. Optional: the same test, on a saved response that breaks the contract.
import saved_responses

r = saved_responses.score_renamed()
check.run_test(test_score_contract, r)
```

### Afterwards, together

1. Why is a token in a secret safer than one in a cell, and what does the secret still not stop?
2. Why write the contract down when the call already works?
3. What would a test that checks only for status 200 let through?

The answer, after you try: [`answers/exercise-02-token-and-contract`](https://github.com/GitRollTraining/irs-bpa-to6-2026-11-02-exercises/tree/main/week-05/day-02/answers/exercise-02-token-and-contract).
