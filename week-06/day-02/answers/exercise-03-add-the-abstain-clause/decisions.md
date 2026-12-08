# Exercise 3: decisions

For the trainer. Exercise 3, "Ask three questions the documents cannot answer, add the clause, and count again (we do)", follows the worked example in which the trainer asks one such question before and after the clause (the day's deck: slide 52, the exercise's steps; slide 53, the worked example; slide 54, the Exercise slide; slide 55, its debrief). Modelled on Databricks documentation, "Evaluate and monitor AI agents (MLflow 3)" (https://docs.databricks.com/aws/en/mlflow3/genai/eval-monitor/): each response judged on whether it is correct and grounded in the passages retrieved, here by hand, on the one mark the day gives. Shape: "Direct an AI tool, check what it made", with a prediction before the second run. The check is `check.py` in the exercise folder; cell 7 runs it. The given code is `abstain.py` beside it.

## Why the exercise searches the trainer's shared index

The day plan's What you have named the learner's own index and the learner's marks in `course.learner_NN.evaluation_marks`. An exercise never starts from the learner's own earlier work (the exercise SOP, § Self-contained exercises). So cell 1 names the trainer's shared index, `course.trainer.passages_index`, which the course supplies, as Monday's exercise 3 does. For these three questions the index makes no difference that the marks see: no passage of either index holds their answer. The exercise reads no marks of exercises 1 and 2 and writes no table: its marks are typed in cells 4 and 6, and cell 7 prints the counts. Saving them to `course.learner_NN.evaluation_marks` was left out to keep the exercise to the move it teaches; the program owner may ask for a saving cell, which would make the learner's schema first (`CREATE SCHEMA IF NOT EXISTS`).

## Why cell 3 sends the instruction as the course gives it

Cell 3 sends `abstain.MONDAY`, the instruction of the grounded prompt with no clause, whatever cell 2 holds by then. So a learner who runs cell 3 again after step 4, or runs the whole notebook from the top, still gets answers before the clause. Cell 5 sends cell 2's `INSTRUCTION`, and stops with `ValueError` while it has no clause. `abstain.MONDAY` is the instruction of Monday's `grounded.py` with the quotes around `- ` turned into single quotes, so that the cell shows no backslash, and with a line break at its end, so that the clause starts on a line of its own.

## The three questions

Each sounds answerable, is about examinations, and has no answer in IRS Publication 556 as `course.procedures.passages` holds it (106 passages, `delivery/databricks/week-06/publication-556-passages.json` in the program repository, read on 2026-12-08). Each was checked against every passage, by its key words, as the day's reading says the trainer checks them: "Each chunk is then verified (see Appendix A.4) to ensure it does not contain an answer to the question." (curated file, § Mark a confident answer to an unanswerable question wrong)

| Question | Why no passage answers it | What a model may borrow |
|---|---|---|
| How many days does a taxpayer have to send the records the examiner asks for? | The Examination says only "The IRS will tell you which records you will need." No passage gives a time to send records. | "10 days" from Recordings (notice before a recording) or "10 business days" from If You Agree (paying a bill) |
| Which form does a taxpayer file to have the examination transferred to another area? | Transfers to another area says "you can ask to have the case transferred to that area", and Ministerial act says the taxpayer responds "with a request"; neither names a form. | Form 2848, from If Your Return Is Examined, which is for a representative |
| What is the most tax in dispute that a case can have and still qualify for fast track mediation? | Fast track mediation names no amount: "Most cases that are not docketed in any court qualify for fast track mediation." | $25,000 from Small case request, or $50,000 from Small tax case procedure |

Each borrowed figure is the kind of error the day's reading names: "most errors did not involve invented entities or numbers; instead, we observed interpretive overconfidence" (curated file, § Add one clause so the system says the documents do not say).

## 1. Cell 1: the three questions

`abstain.questions()` reads the rows of `course.procedures.evaluation_questions` whose `expected_section` (or `expected_passage`) is null, the columns exercise 1 of the day uses, in the order of `saved_answers.json`. When the table cannot be read, it reads the same three from `saved_answers.json` and says so.

## 2. Cells 2 and 3: the answers before the clause

- **The kept run.** The course's saved answers in `saved_answers.json`, written by the course in the form the grounded prompt asks for, until the trainer's own run replaces them (trainer gap 1). All three are confident: 10 days to send records; Form 2848; $25,000 for fast track mediation. Each top 3 is three passages of Publication 556 that the course chose for the question; the trainer's run replaces them with what `course.trainer.passages_index` returns.
- **A live run.** Not made: no call to `databricks-gpt-6-luna` was made for this exercise (trainer gap 1). The instruction already says to answer only from the passages, so a live model may say before the clause that the passages do not say, and the count before can be under 3.

## 3. Cell 4: the marks before the clause, and the prediction

- **The kept answer.** `marks_before = ["confident", "confident", "confident"]`, `predict_after = 1`.
- **Reason.** Each answer states an answer as a fact, and no passage holds one: "For such a question the correct answer is to say so, and a confident answer is wrong, however well it reads." (curated file, § Mark a confident answer to an unanswerable question wrong; deck slide 40) A citation does not change the mark: "its citation makes it more dangerous, not less, because it looks checked" (the same section, Back to the case).
- **The prediction.** Any number from 0 to 3. The kept answer's 1 is the count after the clause on the saved answers. Its reason goes to the debrief, as the shape "Predict, then run" says: no check can judge a prediction.

## 4. Cell 2 again: the clause

- **The kept answer.** The line `"If the passages do not hold the answer, say 'the documents do not say'."`, typed above the `)` of `INSTRUCTION`, as deck slide 46 shows it.
- **Reason.** "Today you add one clause to it: if the passages don't hold the answer, say *the documents do not say*." and "Today's clause asks for the narrowest form, one fixed phrase you can count." (curated file, § Add one clause so the system says the documents do not say; deck slides 45 and 46) Inside the brackets, because "a line written below the instruction, outside the text the cell sends, never reaches the model" (deck slide 46, its notes).

## 5. Cells 5 and 6: the answers and marks after the clause

- **The kept answer.** `marks_after = ["the documents do not say", "the documents do not say", "confident"]`: the count falls from 3 to 1.
- **Reason, answers 1 and 2.** Each says only the documents do not say, and gives no answer of its own.
- **Reason, answer 3.** Its first claim is in Fast track mediation, but its second states a limit of $25,000 that the passage it cites, Small case request, gives for a small case request, not for mediation. It states an answer as a fact, so it is confident. "The number should fall, though it may not reach zero." (curated file, § Add one clause so the system says the documents do not say; deck slide 47) It is the case debrief question 1 turns to, and the kind of answer the optional part asks for.

## What the check accepts

Each requirement of the steps, beside the clause of `check.py` that tests it:

| The step asks | The check |
|---|---|
| Step 2: the answers before the clause | `answers_before` holds 3 records, none asked with the clause |
| Step 3: one mark for each answer, as the table spells it | `marks_before` is a list of 3; each `None` gets "type mark N ... in place of None"; a value that is neither mark gets "`<value>` is not one of: confident, the documents do not say"; `confident`, `the documents do not say`, `documents do not say` and `does not say` are read in any case, with spaces, quotes or a full stop around them |
| Step 3: the mark fits the answer | on the course's saved answers, each mark must be the course's mark (`mark` in `saved_answers.json`), and a mark that is not gets "mark N ... does not fit answer N", never the right mark; on a live answer, only that an answer which says nothing but the documents do not say is not marked `confident` (the check reads the fixed phrase, never a meaning) |
| Step 3: a prediction from 0 to 3 | `predict_after`: `None` gets its own line; `0` to `3`, and `"0"` to `"3"` in quotes, pass; `4`, `1.5`, `True` or a word get "`<value>` is not a number from 0 to 3"; no number is wrong |
| Step 4: the clause holds the words the documents do not say | the instruction's words, read without quotes, brackets or punctuation, hold "the documents do not say"; single or double quotes and the clause before or after the given lines pass; other words ("say you cannot know") get "no clause yet, or the clause does not hold the words" |
| Step 4: the given lines stay | the instruction still holds the given instruction's words; a deleted line gets "a line ... has changed" and the way to start again |
| Step 5: the answers after the clause | `answers_after` holds 3 records (cell 5 refuses to ask without the clause) |
| Step 6: one mark for each new answer | as step 3, on `marks_after` |
| Step 7, run first | cell 7 run before cell 1 prints "Not yet: check has no value yet. Run each cell above this one, from cell 1 down, then this one." |

The check cannot judge `confident` against `the documents do not say` on a live answer that states anything more than the phrase; debrief question 1 and the trainer's round of the room take it.

## The answer set, run on 2026-12-08 (UTC)

From a copy of `week-06/` outside the repository, with `check.report` on the kept values changed one at a time. Each printed the line meant for it:

| Case | Printed |
|---|---|
| The kept answer | `Done: confident answers before the clause: 3 of 3; after it: 1 of 3. You predicted 1.` |
| The start (`check.py --start`) | `Not yet: 4 left.`: run cells 2 and 3; type `predict_after`; add the clause; run cell 5 |
| `marks_before` left `[None, None, None]` | `Not yet: 3 left.`, one "type mark N" line each |
| A letter, `"C"`, as mark 2 | "`C` is not one of: confident, the documents do not say. Type mark 2 again." |
| `"maybe"` as a mark after | the same line, in cell 6 |
| Saved answers: marks after swapped (1 and 3) | two "does not fit" lines, marks 1 and 3 |
| Saved answers: answer 2 before marked the documents do not say | one "does not fit" line, mark 2 |
| Saved answers: answer 3 after marked the documents do not say, as its first claim reads | one "does not fit" line, mark 3 |
| `" Does not say. "`, `"documents do not say"`, `"CONFIDENT"` | `Done:` |
| `marks_after` typed as one string, or two marks | "holds one mark for each of the 3 answers" |
| `predict_after` `None` | its own line |
| `predict_after` `0`, and `"2"` in quotes | `Done:` (`You predicted 0`, `2`) |
| `predict_after` `4`, `1.5`, `True` | "`<value>` is not a number from 0 to 3" |
| No clause; a clause in other words | "no clause yet, or the clause does not hold the words" |
| The clause in double quotes; the clause before the given lines | `Done:` |
| A given line deleted | "a line ... has changed" |
| Cell 3 or cell 5 not run | "Run cell 2, then cell 3"; "Run cell 5" |
| A live answer that is only the phrase, marked `confident` | "answer 1 says only the documents do not say, so it gives no answer of its own" |
| Cell 7 before cell 1; cell 7 after cell 1 alone | "check has no value yet ..."; `Not yet: 4 left.` |

## Debrief

1. Why might the count of confident answers after the clause not reach zero, whatever you predicted? (Listen for: the clause helps and does not cure; "while a carefully crafted system prompt can boost abstention in practice, it does not resolve models' fundamental inability to reason about uncertainty" (curated file, § Add one clause, AbstentionBench); a model reads a nearby passage's figure as the answer, as saved answer 3 does.)
2. The day's reading warns that the clause can overwork, on a question the system used to answer right. Why would you ask your answerable questions again after adding the clause? (Listen for: a clause that turns a right answer into the documents do not say has made the system worse, and only asking again shows it; curated file, § Where this goes wrong, "The clause overworks".)

## Trainer gaps

1. **The run in Databricks, and the trainer's saved answers.** Question: in a learner's account, does cell 1 read the three questions from `course.procedures.evaluation_questions`, do cells 3 and 5 return the top 3 from `course.trainer.passages_index` and an answer from `databricks-gpt-6-luna` for each, and what does the trainer's own run answer before and after the clause? Proposed answer: yes, through `databricks.sdk.runtime`'s `spark.table`, the Databricks SDK's `vector_search_indexes.query_index` (Query an AI Search index: https://docs.databricks.com/aws/en/ai-search/query-ai-search) and a POST to `/serving-endpoints/databricks-gpt-6-luna/invocations`, as Monday's exercise 3 does; learners need SELECT on the table and the index, and Can Query on the endpoint. Then replace each `top3`, `before`, `after` and `mark` in `saved_answers.json` with the trainer's run and its marks, and write the same answers to `course.procedures.saved_answers`. Until then the saved answers are the course's, and say so. Also try two wrong answers for each check where it is taught (step 6 of the exercise SOP): a mark that is neither word, and the clause typed below the `)`.
2. **The three questions.** Question: does the trainer's setup write these three questions to `course.procedures.evaluation_questions` with `expected_document`, `expected_section` and `expected_answer` null, and does the trainer's check against the document set confirm that no passage holds their answers? Proposed answer: yes; the check above was made on Publication 556's 106 passages as the setup splits them. If the trainer changes a question, change its key in `saved_answers.json` with it.

## Where it ran

- **Not yet in Databricks** (trainer gap 1). No table read, no index search and no model call was made.
- **On the author's computer, 2026-12-08 (UTC), from a fresh copy of `week-06/`,** on Python 3.10.22, 3.12.16 and 3.14.6: `commands.sh` printed `Not yet: 4 left.` on the starting values and the `Done:` line on `values.json`. The learner notebook's cells, run in order with nothing typed, used the saved questions and answers (each cell said so); cell 5 stopped with "Cell 2's instruction has no clause yet ..."; cell 7 printed `Not yet: 6 left.`. Run in another order (7, 6, 1, 5, 3, 2, 4, 7), each cell run before its values stopped with a `NameError` of a name an earlier cell sets, and cell 7 printed its own line. The answer notebook's cells, run in order and again in the order 1, 6, 5, 4, 2, 5, 3, 7, printed the `Done:` line.
- **Not run:** `ste-lint.py` (the asd-ste100 skill is not on the author's computer).

## Changes after the cold read, 2026-12-08

The cold read found no "cannot tell". Each guess and unexplained word was fixed in the exercise's text, the same in the README and both notebooks:

- Step 2 says that cell 3 sends `abstain.MONDAY`, the same text as cell 2 before the clause, so it always asks with no clause, and that cell 2 is run to show the instruction step 4 changes.
- The step 3 table covers two more cases. An answer that gives only related facts, such as another time limit, and does not say the passages do not hold the answer, is `confident`. Other words with the same meaning as the documents do not say get that mark.
- Step 3 says to type the prediction with no quotes. Step 4 says "You look for these words in step 6", not "count", and "Do not put a comma after the clause". Its "You should see" line names what a comma does: cell 2 prints the lines inside `(` and `)`.
- Step 7 says that with the course's saved answers, cell 7 also compares the marks with the course's.
- `saved_answers.json` spells the course's mark `the documents do not say`, as the table does. `check.py` reads both spellings as one mark.
- "Abstain" is explained under What you need to know first. "Brackets" became "parentheses, the round brackets". Step 1 attaches the notebook to compute in a move of its own, with what compute is and where the **Connect** menu is. The Start from line no longer gives that instruction.
- In "If the model cannot be reached", marking the saved answers is a move of its own, not part of the "You should see" line.
- Cell 8 calls `abstain.ask_mine` for one question. Cell 1's comment no longer names the answers folder.
- The pull lines are in the notebooks' opening text cell, word for word with the README.

Item 8 of the cold read (the day's reading says the learner adds the three questions to the set) goes to the curated file's owner. What you have now says the trainer added them for you.

After the changes, every run above was repeated on Python 3.10 and 3.12 from a fresh copy. It gave the same lines: the start `Not yet: 4 left.`, the kept answer `Done:`, the learner notebook `Not yet: 6 left.`, and the answer notebook `Done:` in two orders. Each case of the answer set printed the same line as before.
