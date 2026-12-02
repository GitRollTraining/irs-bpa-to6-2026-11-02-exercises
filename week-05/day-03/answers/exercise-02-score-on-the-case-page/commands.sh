#!/bin/sh
# Exercise 2's answer, checked with no endpoint call:
#   sh week-05/day-03/answers/exercise-02-score-on-the-case-page/commands.sh
# Run it from the course folder, with the course's .venv on. It runs the exercise's check on the
# starting folder (no get_score, no prediction: it prints Not yet), then on this answer folder (its
# reference-app holds get_score from get_score_from_tuesday.py, and its notebook's cell 3 holds the
# prediction: it prints Done:). The check gives get_score a stand-in endpoint; no request leaves the
# computer. The run against the real endpoint is the learner's own look at the page in step 6.
set -e
python3 week-05/day-03/exercise-02-score-on-the-case-page/check.py
python3 week-05/day-03/exercise-02-score-on-the-case-page/check.py week-05/day-03/answers/exercise-02-score-on-the-case-page
