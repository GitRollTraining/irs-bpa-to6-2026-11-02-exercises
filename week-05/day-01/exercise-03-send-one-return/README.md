# Exercise 3: Send one return to your endpoint, change one value, then leave a field out (we do)

**Goal:** After this exercise, you can send one return to an endpoint and read its answer: a score, or a message for a missing field.

**Scenario:** Tuesday's code will send exactly this request. You send it by hand first. Then you see what one changed value does to the score, and what the endpoint does when a field is missing.

**(we do):** you do the steps that the trainer just showed, on your own endpoint.

**AI tool:** none.

**Where you work:** **Query endpoint**, on your endpoint's page in the workspace's **Serving** page. Also this notebook, `week-05/day-01/exercise-03-send-one-return/exercise.ipynb`, in your Git folder of the course in Databricks. Close each tip or Genie Code offer that Databricks shows. They change nothing you need.

**Done when:** cell 2 holds three results: two scores and the message for a missing field.

The two scores are for the given return and for the return with one changed value.

**The check:** cell 3. It prints `Done:` when three things are true. First, your first score is the score that the endpoint gives for the given return. Second, the fields that you name are fields of the request. Third, cell 2 holds what you expected, `i_expect`, and the message.

**Cells:** a cell's number is the `# N.` comment on its first line. Do not use the gray number that Databricks shows.

**The day's reading:** today's text on the week page, which the trainer taught from. A quote marked "The day's reading says" comes from it.

**Optional part:** Finished early? Cell 4 asks one more question.

**What you have:**

- `request.json`, beside this notebook: the request body for one return that the course made up. Its field names are the model's signature: the twelve features of the model that week 4 trained. Cell 1 prints it.
- `check.py`, given code beside this notebook. Cell 3 runs it.
- An endpoint that serves the course's model. Your endpoint from exercise 2 is not needed: the trainer's spare endpoint serves the same model, and the trainer writes its name in the chat.

**Start from:** this notebook, pulled today, as the course gives it, attached to the compute the trainer names, and an endpoint whose state is Ready. New here: the signature and a JSON body.

### Before step 1. Pull today's files

**Why:** the course changes exercises between days, and only a pull brings in the current version.

In your Git folder of the course, open the branch menu, then choose **Pull**.

You should see: this exercise's folder, `week-05/day-01/exercise-03-send-one-return`, named exactly as in this README, and its notebook, `exercise.ipynb`, in it.

### Step 1. Send the given return

The request body is JSON in the form `dataframe_split`: a list of column names, `columns`, and a list of rows, `data`. This body has one row, one return. Each number sits at the same place as its name in `columns`. The names are the return's amounts and ratios, as week 4 built its features. You do not need their meanings today.

Your endpoint: your own endpoint is not needed. The spare endpoint serves the course's model, and the trainer writes its name in the chat. If you have an endpoint of your own whose state is **Ready**, you can use it instead. This week every learner's model is the course's model, so both take these twelve fields.

1. Run cell 1. You should see the request body, which starts with `{"dataframe_split":`.
2. Select the whole body that cell 1 printed, from the first `{` to the last `}`.
3. Copy it.
4. In the workspace's left sidebar, click **Serving**.
5. Click the name of your endpoint. You should see its state: **Ready**. If it is not ready, see "If the endpoint does not answer".
6. Click **Query endpoint**, at the top right of the endpoint's page.
7. Click the **Browser** tab. It is a tab of Query endpoint, for a request that you send from this page.
8. Delete the text in the request box.
9. Paste the body.
10. Click **Send Request**.

You should see a response under the request, such as `{"predictions": [...]}` with one value in the list. The day's reading says what it is:

> You sent one row; in this training's reading, one value comes back: the score for that return.

11. In cell 2, type your endpoint's name as `endpoint_name`.
12. Type that value as `first_score`. Brackets and quotes around it do not matter.

Do not run cell 2 yet.

Notebook cell 1:

```python
# 1. The request body for one made-up return. You do not need to change this cell.
import json, os, sys
sys.path.insert(0, os.getcwd())  # the folder of this notebook, which holds request.json and check.py

body = json.loads(open("request.json", encoding="utf-8").read())
print(json.dumps(body))
```

### Step 2. Change one value and send again

The request box still holds the body you sent.

1. In the row, change one number. Keep it at its place. Keep the commas between the numbers. If you are not sure which, change `other_income_amt`, the fourth number, from `22860` to `0`: a return with no other income.
2. Leave the other numbers as they are, `total_income` too. You test one value at a time.
3. Click **Send Request**.
4. In cell 2, type the name of the field you changed as `changed_field`.
5. Type the new value under `predictions` as `second_score`.

You should see one value under `predictions` again. It can be the same as the first score, or another value.

### Step 3. Predict: a score, or a message?

Next you send the body with one field left out. The model's signature requires each of the twelve fields. The day's reading says what the signature is:

> Think of it as a contract that specifies exactly what data your model expects and what it will return.

1. In cell 2, type what you expect back as `i_expect`: `a score` or `a message`.

### Step 4. Leave a field out

1. Run cell 1 again. You start again from the given return, not from your changed one.
2. Copy the body that cell 1 printed.
3. In the request box, delete the text.
4. Paste the body.
5. In `columns`, delete the last name, `"deduction_to_agi"`, and the comma before it. The last one is the easiest to delete, as no comma comes after it.
6. In the row, delete the last number, `0.459`, and the comma before it.
7. Click **Send Request**.

You should see no `predictions`. You should see a message. MLflow gives the rule for a required field: "Must be present or validation fails".

8. In cell 2, type the field you deleted as `removed_field`.
9. Find the part of the message that names the field you deleted. Copy it into cell 2 as `message`. If no part names it, copy the message's first sentence.
10. Run cell 2. You should see your results.

Notebook cell 2:

```python
# 2. Your results. Type each one between the quotes. Run this cell in step 4.
endpoint_name = ""     # step 1: the endpoint you sent to, such as learner-07-case-selection
first_score = ""       # step 1: the value under predictions
changed_field = ""     # step 2: the field whose value you changed
second_score = ""      # step 2: the value under predictions after the change
i_expect = ""          # step 3: a score, or a message
removed_field = ""     # step 4: the field you deleted
message = ""           # step 4: the part of the message that names it

print(f"Score: {first_score}. After {changed_field} changed: {second_score}.")
print(f"Without {removed_field}, you expected {i_expect}, and the endpoint said: {message}")
```

### Step 5. Check

1. Run cell 3. It sends the given body to the endpoint in cell 2 once more, and compares the score with your first score. It prints `Done:`, or `Not yet:` and a list of what to do.
2. If it says `Not yet:`, do the step it names.
3. Run cell 2.
4. Run cell 3 again.

Notebook cell 3:

```python
# 3. Check. You do not need to read this code. It runs check.py, beside this notebook.
import check

print(check.in_notebook(globals()))
```

### If the endpoint does not answer

Do this if one of these is true:

- The endpoint's state is not **Ready**.
- **Send Request** waits for more than a minute.
- The response to the given body is an error.

1. Look at the endpoint's state on the **Serving** page. An endpoint that scaled to zero answers after a cold start, so the first request can wait.
2. If it is still not ready, tell the trainer, and use the spare endpoint whose name the trainer gives you.
3. If the response to the given body is an error, copy the body from cell 1 again: a deleted character changes the JSON.

### Finished early?

Optional: cell 3 does not check it.

1. Send the given body with one other change at a time.
2. In cell 4, write one field whose change left the score as it was, and one field whose change moved it.
3. Run cell 4.

Notebook cell 4:

```python
# 4. Optional: one field that left the score as it was, one that moved it.
same_score = ""
moved_score = ""

print("Same:", same_score or "(empty)", "| Moved:", moved_score or "(empty)")
```

### Afterwards, together

1. A push is how far one feature moves one return's score up or down (week 4). Why did one changed value move the score as it did?
2. Why does the endpoint refuse a missing field, not guess it?
3. A token is a secret string that proves who is calling. What will Tuesday's code need that Query endpoint did not ask for?

The answer, after you try: [`answers/exercise-03-send-one-return`](https://github.com/GitRollTraining/irs-bpa-to6-2026-11-02-exercises/tree/main/week-05/day-01/answers/exercise-03-send-one-return).
