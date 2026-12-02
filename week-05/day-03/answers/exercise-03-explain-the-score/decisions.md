# Exercise 3: decisions

For the trainer. Exercise 3, "Show the explanation beside the score, write why the case scored as it did, then reload with a wrong token (we do)", follows the worked example of the explanation turned on and one case read aloud (the day's deck, slide 53; the exercise is slide 54, its debrief slide 55). Modelled on: none found (the day 3 search, 2026-12-01); its shape is Follow and confirm, then a written explanation. The check is `check.py` in the exercise folder; cell 5 runs it.

## 1. The start

- Exercise 2's answer as its tracked copy (`reference-app`), with `get_score` already in `scoring.py`; a diff of the two folders shows only the folder path in `reference-app/README.md`. A learner who did not do exercise 2 loses nothing.
- `why-it-scored.md` holds a heading and a comment only.

## 2. Step 2: the one marked line

- **The answer.** `SHOW_EXPLANATION = True` in `reference-app/app.py`.
- **Reason.** The case page then calls `explain.top_pushes`, which returns the three features that moved the case's score most, each with a plain name and the direction of its push.
- **The reading's line.** "The function that returns them is given. You change one marked line to turn it on." (the day's curated file, § Show why the case scored as it did; deck slide 46)

## 3. How the explanation is computed (the block's former trainer gap)

- `explain.top_pushes` reads `data/pushes.json`, a table that the course made up in the form of week 4's pushes: for each case, one number per feature, above 0 up and below 0 down. It sorts the features by the size of the push and returns the first three, with a plain name and a direction. It shows no number.
- **Why a table and not the endpoint.** The class has one endpoint per learner, serving the model as week 4 logged it, and one token; the served model returns only its score. A table needs no change to the served model, adds no call and no idea to the block, and is the second choice that the outline names ("read from a prepared table of week 4's values").
- **Its limit.** The table is not computed from the served version. A trainer gap: the trainer replaces it with week 4's SHAP values for these cases under version 1, the version served after block 1's rollback (proposed: run week 4 day 4's given SHAP cell on the course model for the cases' feature rows, and write the values into `data/pushes.json` in the same form). Debrief question 3 asks what to check before an examiner trusts them.

## 4. Step 3: the page

- CS-2026-0002's three features, the largest first: Other income (line 8), pushed the score up; Deduction as a share of adjusted gross income, up; Tax withheld (line 25), down.
- **The reading's line.** "The page shows a direction and not a size." (the day's curated file, § Show why the case scored as it did; deck slide 47)

## 5. Step 4: the two sentences

- **The kept answer.** "Other income and the deduction as a share of adjusted gross income pushed this case's score up the most. The tax withheld pushed it down."
- **Reason.** Each sentence names features in the page's plain words and says which way they pushed, and claims no more.
- **The reading's lines.** "Your sentences take the same form: name the feature in plain words and say which way it pushed." and "Do not write that the feature *caused* the score to be right, or that changing it would change the outcome." (the day's curated file, § Show why the case scored as it did; deck slides 48 and 49)
- **What else the check accepts.** Any two or more sentences that name at least two of the three features (by a word of each plain name: "other income", "deduction", "withh"), with a direction word (up, down, raised, lowered, higher, lower, above, below and the like), and with no "cause", "would change", "will change" or "prove". The wording is the learner's own.

## 6. Steps 5 and 6: the wrong token

- **The prediction.** `no score now`. Reason: the endpoint answers a wrong token with a status code other than 200 (401 or 403: day 2's curated file says no Source states which), and `get_score` returns *no score now* for any status code other than 200.
- **The page.** Selection score `no score now`, and no **Why this score**: the template's `{% if case.score != "no score now" and case.explanation %}` hides it. The reading's line: "With no score there is nothing to explain, and three features left on the page from an earlier call would describe a number the examiner cannot see." (the day's curated file, § Show why the case scored as it did; deck slides 50 and 51)

## 7. Afterwards: the debrief's starting answers

1. A push's size is measured on the scale of whatever the explanation method explains, and an examiner who reads a bare number beside a feature could take it for points of score, so the page leaves the number out (the day's curated file, the training's own reading).
2. The pushes describe what the model did with this case. They do not say that the model is right about it: "Shapley values can be misinterpreted." (the day's curated file). The three features are the start of a review, never its result.
3. Where the pushes came from, and for which version: these are made up by the course, so before an examiner trusts a page, the pushes should come from week 4's SHAP values for the version that the endpoint serves (after a promotion, the score is version 2's while a version 1 table stays the same). The question rests on the exercise's What you have: "The course made up these pushes, in the form of week 4's."

## 8. Optional part

Several cases have one, for example CS-2026-0005: its largest push, Total tax (line 24), pushed the score down. Not checked.

## Where it ran

- **On the author's computer, 2026-12-02 (UTC), Windows, Python 3.12 and 3.10:** `check.py` printed `Not yet: 3 left.` on the start and the `Done:` line on this answer; the notebook's cells, run by nbclient from a fresh copy of the folder with a stand-in `code` first on `PATH`, printed the same, on the start and with the answer's changes made in the start's own files, run before exercise 2.
- **Against a local stub endpoint, not Databricks (plan gate 4):** the page of CS-2026-0002 showed the stub's score and the three lines of section 4; with a wrong token the stub answered 401 and the page showed `no score now` and no **Why this score**. The record is in the Program repository's `domains/irs-bpa-to6-serving-the-model/days/day-03/exercises-notes.md`.
- **Not run where it is taught:** the Workstation calling the class's Databricks endpoint with the class's token and a wrong token. A trainer gap (the block's Trainer input).
