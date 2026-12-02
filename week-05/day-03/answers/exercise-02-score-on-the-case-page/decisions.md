# Exercise 2: decisions

For the trainer. Exercise 2, "Put your `get_score` function in the case workbench and open a case page that shows the served score (we do)", follows the worked example of the same change in the trainer's copy (the day's deck, slide 38; the exercise is slide 39, its debrief slide 40). Modelled on: none found (the day 3 search, 2026-12-01); its shape is Follow and confirm, as week 2 day 1's exercises in the same application. The check is `check.py` in the exercise folder; cell 4 runs it. The course made up every value in the workbench's data.

## 1. The start: the day's copy of the case workbench

- **Where it came from.** Week 2's newest state of the application: `week-02/day-01/answers/exercise-03-use-a-skill/reference-app`, the answer of the last week 2 exercise that changed it (week 2's days 2 and 3 do not use the application). The three files that the skill in that exercise wrote (`task_plan.md`, `findings.md`, `progress.md`) are left out: they are a record of that run, not part of the application.
- **What changed, and only that.** (a) Each case in `data/cases.json` holds, under `features`, the twelve input fields of the course model's signature, in the order of week 5 day 1's `supply.py` and `request.json`; the values are made up (`data/README.md` says so). (b) `scoring.py`: it reads `ENDPOINT_URL` and `ENDPOINT_TOKEN`, sets `COLUMNS` and `TIMEOUT_SECONDS` (30 seconds, the course's choice), and has the marked place for `get_score`. (c) `app.py` and `templates/case.html`: the case page shows what `get_score` returns, or *no score now*. (d) `explain.py` and `data/pushes.json`, turned off by `SHOW_EXPLANATION = False` (exercise 3 turns it on).
- **The case list** still shows the fixed rule's score of week 2. Only the case page asks the endpoint.

## 2. Step 2: get_score in the marked place

- **The answer.** The function in `get_score_from_tuesday.py`, pasted between the two `# =====` lines of `reference-app/scoring.py` (the answer's copy). The names in it, `ENDPOINT_URL`, `token`, `COLUMNS` and `TIMEOUT_SECONDS`, are the ones `scoring.py` sets above that place.
- **Reason.** The case page calls `score_for`, which calls `get_score`; the function needs the names that the module gives it, and the module reads the address and the token from the environment, so the code holds neither.
- **The reading's lines.** "You paste Tuesday's function into a given module of the workbench, in a marked place." and "The code holds only the names of the variables." (the day's curated file, § Show the served score on the case page; deck slides 32 and 35)
- **What else the check accepts.** Any `get_score` that sends one row of `dataframe_split` with `COLUMNS` to `ENDPOINT_URL`, with the header `Authorization: Bearer <token>` and a timeout, and returns the first value under `predictions`. The check gives it a stand-in for `requests.post`; it calls no endpoint.

## 3. Step 3: the prediction

- **The answer.** `no score now`.
- **Reason.** An environment variable belongs to the terminal where it was set. A workbench started in another terminal has no `ENDPOINT_URL`, so `score_for` makes no call and returns *no score now*.
- **The reading's line.** "An environment variable. A named value that you set in the terminal before you start a program. The program reads the value when it runs." (the day's curated file, the parts you will touch today; deck slide 35)
- **What else the check accepts.** The words in any case, with or without a full stop.

## 4. Steps 4 and 5: the two variables, and the search for the token

- **The names.** `ENDPOINT_URL` and `ENDPOINT_TOKEN`, chosen when this copy was built (the block's former trainer gap, "the names of the two environment variables"). `ENDPOINT_URL` has the name that Tuesday's code gives the address.
- **`read -rs ENDPOINT_TOKEN`.** The token is pasted at a prompt that does not show it, so it is not on the screen and not in the shell's history file. Bash's `read`: "-s Silent mode. If input is coming from a terminal, characters are not echoed." (GNU Bash manual, https://www.gnu.org/software/bash/manual/bash.html#index-read)
- **The search.** `grep -rnF "${ENDPOINT_TOKEN:0:8}" .` finds nothing in the supplied files. The reading's line: "Catch it by searching the application's files for the token's first characters before you save your work." (the day's curated file, § Where this goes wrong; deck slide 36)

## 5. Step 6: the page

- **What the learner sees.** Selection score, then the score that the learner's endpoint returned for CS-2026-0002. The exercise names no value: it is whatever the served version returns for the case's made-up features.
- **Why it can show *no score now*.** `ENDPOINT_URL` not set (the terminal prints a line about it); an endpoint that scaled to zero and is slow on the first call (wait and reload); a token the endpoint refuses. The fallback is the spare endpoint.

## 6. Afterwards: the debrief's starting answers

1. The workbench runs on the Workstation, outside the notebook. "A program outside Databricks can read a secret with `dbutils.secrets` in remote development, for example through Databricks Connect, which this week does not use, so the application reads the address and the token from environment variables" (day 2's curated file, § What this sets up).
2. The examiner works in the application, not in a notebook: "Your work in Compliance ends in an application like this one: the examiner never sees a notebook." (the day's curated file, § Show the served score on the case page)
3. Good: only the programs that this terminal starts can read the token. A problem: each new terminal, and each restart of the Workstation, needs the two variables again, or the page shows *no score now* (step 3's prediction).

## 7. Optional part

A second case's score: whatever the endpoint returns for it. The comparison of the two cases' `features` is not checked.

## Where it ran

- **On the author's computer, 2026-12-02 (UTC), Windows, Python 3.12 and 3.10:** `check.py` printed `Not yet: 2 left.` on the start and the `Done:` line on this answer; the notebook's cells, run by nbclient from a fresh copy of the folder with a stand-in `code` first on `PATH`, printed the same, on the start and with the answer's changes made in the start's own files; the workbench's 13 tests pass.
- **Against a local stub endpoint, not Databricks (plan gate 4):** the workbench of this answer, started with `flask --app app run` and the two variables pointing at the stub, showed `<dt>Selection score</dt><dd>yes</dd>` on the page of CS-2026-0002 (the stub's own reply); with a wrong token the stub answered 401 and the page showed `no score now`. The record is in the Program repository's `domains/irs-bpa-to6-serving-the-model/days/day-03/exercises-notes.md`.
- **Not run where it is taught:** the Workstation calling the class's Databricks endpoint with the class's token. A trainer gap (the block's Trainer input).
