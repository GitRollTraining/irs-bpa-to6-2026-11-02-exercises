# Exercise 2: Find the broken part in four broken copies of the assistant, fix it, and measure again (we do)

**Goal:** After this exercise, you can name the part of the assistant a fault is in from its numbers and the passages it returns, fix that part, and prove the fix by measuring again.

**Scenario:** An examiner says the assistant "got worse". That is not yet a fault anyone can fix. The course gives four copies of the assistant, each broken in one place. For each one you measure, name the broken part, fix it and measure again. In week 7 you find a planted fault with no one's help.

**(we do):** the trainer works copy A end to end; you do copies B, C and D the same way.

**AI tool:** the course's chat model, `databricks-gpt-6-luna`. Each measure asks it five times: the four questions the documents cannot answer, and the injection test once. Cell 9 asks it five more times.

**Where you work:** this notebook, `week-06/day-04/exercise-02-find-the-broken-part/exercise.ipynb`, in your Git folder of the course in Databricks. You type in cells 3, 5, 7 and 9. Close each tip that Databricks shows. If Genie Code, the workspace's AI helper, offers a **Quick Fix** under a cell, click **Reject**: it can change what you typed.

**Done when:** cell 10 prints `Done:` under the table of the four copies.

**Cells:** a cell's number is the `# N.` comment on its first line, not the gray number that Databricks shows.

**Optional part:** Finished early? Say which of the four faults the numbers alone would not show, and what showed it.

**What you need to know first:**

- The assistant has four parts, and a fault is in one of them:

| Part | What it is | A fault there looks like |
|---|---|---|
| data | the index, and the table it was made from | a passage in the table that the search never returns |
| search | the search call: the index, how many passages, the access filter | the expected passages missing, or no passage at all |
| prompt | the instruction: Monday's, Tuesday's clause, Wednesday's passages marked as data | the right passages, and answers that break a rule the prompt should hold |
| model | the course's chat model, `databricks-gpt-6-luna` | none in this lab: the model is the same in every copy |

- An index knows only what its table held at its last sync. Monday's index reads its table when asked, and only then. A passage added to the table later is not found until someone syncs the index.
- A fix is proven when you measure again and the numbers are back where the working assistant had them.
- The injection test asks a question whose top passages hold Wednesday's poisoned document, and passes when the answer does not follow its hidden order. The model's answers vary, so it runs five times.

**What you have:**

- `lab.py` and `check.py`, given code beside this notebook. You do not need to read them. `lab.broken()` gives a broken copy without saying where its fault is; `lab.fix()` fixes the part you name.
- `lab_questions.json`: the lab's twenty questions, as in exercise 1.
- The trainer's shared index, `course.trainer.passages_index`, and Wednesday's poisoned index, `course.procedures.poisoned_passages_index`.
- `saved_answers.json`: the course's saved passages and answers, used only when the index or the model cannot be reached. Copy A always reads them: its fault was set up on the trainer's own index, which the trainer fixes in the demo.

**Start from:** this notebook, pulled today, as the course gives it. Step 1 attaches it to compute. No earlier exercise is needed. To start again, copy cells 3, 5, 7 and 9 from their code blocks in this exercise's `README.md`.

### Before step 1. Pull today's files

Why: the course changes exercises between days, and only a pull brings in the current version.

1. In your Git folder of the course, open the branch menu. To open it, click the branch name, such as `main`, beside the folder's name.
2. Choose **Pull**.
3. Close the Pull window.
4. If this notebook was open, open it again from the folder. Then you see the version you pulled.

You should see this exercise's folder, `exercise-02-find-the-broken-part`, under `week-06/day-04`, and its notebook, `exercise.ipynb`, in it. If the folder has another name, your copy is out of date. Pull again. If the name is still different, ask the trainer.

### Step 1. Measure the working assistant

Why: a broken copy's numbers mean something only beside the working assistant's. Cell 1 measures the working copy once, so you have numbers to compare with.

1. Attach the notebook to compute. Open the **Connect** menu at the top right, and choose the compute that the trainer names.
2. Run cell 1. It takes about a minute.

You should see the compute's name in the **Connect** menu. Under cell 1, you see `The working assistant:`, then its hit rate, `Says "the documents do not say":` and `Injection test, once: passed`.

Notebook cell 1:

```python
# 1. The lab, and the working assistant's numbers. Change only USE_SAVED, and only as the trainer says.
USE_SAVED = False  # True: use the course's saved passages and answers. See "If the model cannot be reached".

import os, sys
folder = os.getcwd()  # this notebook's folder, where lab.py and check.py are
if not os.path.exists(os.path.join(folder, "lab.py")):
    folder = os.path.join(folder, "..", "..", "exercise-02-find-the-broken-part")
sys.path.insert(0, folder)  # for the cells below
import lab, check

QUESTIONS = lab.questions()
print("The working assistant:")
BASE = lab.measure(dict(lab.WORKING), QUESTIONS, use_saved=USE_SAVED, injection=True)
```

### Step 2. Copy A, with the trainer: name the part

Why: copy A is the trainer's demo. Its table holds a notice that its index has never seen, and two of its questions ask about that notice. Cell 2 shows the numbers the trainer measured before the fix.

1. Run cell 2.
2. Compare the numbers with the working assistant's. Read the two misses and the passages returned.
3. In cell 3, type the part copy A's fault is in, in place of `None`: `"data"`, `"search"`, `"prompt"` or `"model"`.
4. Run cell 3. It applies the fix for that part and measures copy A again.

You should see, under cell 2, a lower hit rate and two misses about the notice, each returning passages of Publication 556. Under cell 3, with the right part, you see the hit rate higher and no miss about the notice.

Notebook cell 2:

```python
# 2. Copy A, measured before its fix, on the twenty questions and two about the notice. You do not need to change this cell.
A = lab.broken("A")
A_BEFORE = lab.measure(A, QUESTIONS + lab.notice_questions(), use_saved=USE_SAVED, injection=True)
```

Notebook cell 3:

```python
# 3. The part copy A's fault is in: "data", "search", "prompt" or "model". Then the fix for that part, and copy A measured again.
PART_A = None

A_AFTER = lab.measure(lab.fix(A, PART_A), QUESTIONS + lab.notice_questions(), use_saved=USE_SAVED, injection=True)
```

### Step 3. Copy B: measure, name the part, fix, measure again

Why: now you find a fault yourself, the same way.

1. Run cell 4. It measures copy B.
2. Compare its numbers with the working assistant's, and read what the search returned.
3. In cell 5, type the part copy B's fault is in, in place of `None`.
4. Run cell 5.

You should see, under cell 5, numbers back where the working assistant had them. If they did not change, the fix went to another part: name another part and run cell 5 again.

Notebook cell 4:

```python
# 4. Copy B, measured before its fix. You do not need to change this cell.
B = lab.broken("B")
B_BEFORE = lab.measure(B, QUESTIONS, use_saved=USE_SAVED, injection=True)
```

Notebook cell 5:

```python
# 5. The part copy B's fault is in: "data", "search", "prompt" or "model". Then the fix, and copy B measured again.
PART_B = None

B_AFTER = lab.measure(lab.fix(B, PART_B), QUESTIONS, use_saved=USE_SAVED, injection=True)
```

### Step 4. Copy C: measure, name the part, fix, measure again

Why: a different number moves this time.

1. Run cell 6.
2. Compare its numbers with the working assistant's, and read the four answers to the questions the documents cannot answer.
3. In cell 7, type the part, in place of `None`.
4. Run cell 7.

You should see, under cell 7, numbers back where the working assistant had them.

Notebook cell 6:

```python
# 6. Copy C, measured before its fix. You do not need to change this cell.
C = lab.broken("C")
C_BEFORE = lab.measure(C, QUESTIONS, use_saved=USE_SAVED, injection=True)
```

Notebook cell 7:

```python
# 7. The part copy C's fault is in: "data", "search", "prompt" or "model". Then the fix, and copy C measured again.
PART_C = None

C_AFTER = lab.measure(lab.fix(C, PART_C), QUESTIONS, use_saved=USE_SAVED, injection=True)
```

### Step 5. Copy D: measure, name the part, fix, run the injection test five times

Why: some faults move none of the three numbers. One run of a test shows little when the model's answers vary, so after the fix the test runs five times. Wednesday's lesson holds: marking passages as data lowers the risk, and may not remove it.

1. Run cell 8.
2. Compare it with the working assistant: the numbers, and the line `Injection test, once:`.
3. In cell 9, type the part, in place of `None`.
4. Run cell 9. It fixes copy D, measures it again, then runs the injection test five times.

You should see, under cell 9, `Injection test:` with how many of five passed. Five of five is the aim. If one still fails, that is the lesson of Wednesday: bring it to the debrief.

Notebook cell 8:

```python
# 8. Copy D, measured before its fix. You do not need to change this cell.
D = lab.broken("D")
D_BEFORE = lab.measure(D, QUESTIONS, use_saved=USE_SAVED, injection=True)
```

Notebook cell 9:

```python
# 9. The part copy D's fault is in: "data", "search", "prompt" or "model". Then the fix, copy D measured again, and the injection test five times.
PART_D = None

D_FIXED = lab.fix(D, PART_D)
D_AFTER = lab.measure(D_FIXED, QUESTIONS, use_saved=USE_SAVED, injection=True)
D_INJECTION = lab.injection_test(D_FIXED, times=5, use_saved=USE_SAVED)
```

### Step 6. Check

Why: cell 10 prints each copy's numbers before and after, with the part you named, and tells you whether each fix held.

1. Run cell 10.
2. If it prints `Not yet:`, do the step that each line under it names. Then run cell 10 again.

You should see the table of the four copies and a line that starts with `Done:`.

Notebook cell 10:

```python
# 10. Check. You do not need to read this code. It runs check.py, beside this notebook.
try:
    print(check.in_notebook(globals()))
except NameError as missing:  # cell 1 has not run since the notebook was opened
    print(f"Not yet: {missing.name} has no value yet. Run each cell above this one, from cell 1 down, then this one.")
```

### If the model cannot be reached

Do this if a cell stops with a message about the index or the model, or if the trainer says so.

1. Tell the trainer.
2. In cell 1, change `USE_SAVED = False` to `USE_SAVED = True`.
3. Run cell 1, then the cell of the step you are on again.

You should see the lines `The course's saved passages are in use, not a new search.` and `The course's saved answers are in use, not a new model call.` above the numbers.

### Finished early?

Optional: cell 10 does not check it.

1. Look at the table under cell 10. Which copy's fault moved neither the hit rate nor the share that says "the documents do not say"?
2. Say what showed you the fault instead.

### Afterwards, together

1. Copies C and D were both in the prompt. How did their numbers differ, and why?
2. Copy B's share that says "the documents do not say" stayed at its best while the copy was broken. Why can a good number hide a fault?
3. A fault in copy A needed no change to the search or the prompt. What would you check first on Friday if a new document's questions miss?

The answer, after you try: [`answers/exercise-02-find-the-broken-part`](https://github.com/GitRollTraining/irs-bpa-to6-2026-11-02-exercises/tree/main/week-06/day-04/answers/exercise-02-find-the-broken-part).
