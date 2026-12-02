#!/bin/sh
# Exercise 3's answer, checked with no endpoint call:
#   sh week-05/day-03/answers/exercise-03-explain-the-score/commands.sh
# Run it from the course folder, with the course's .venv on. It runs the exercise's check on the
# starting folder (explanation off, no sentences, no prediction: it prints Not yet), then on this
# answer folder (SHOW_EXPLANATION = True in reference-app/app.py, two sentences in why-it-scored.md,
# the prediction in the notebook's cell 4: it prints Done:). The check opens the page with a stand-in
# endpoint that accepts the call, then with one that refuses it; no request leaves the computer.
set -e
python3 week-05/day-03/exercise-03-explain-the-score/check.py
python3 week-05/day-03/exercise-03-explain-the-score/check.py week-05/day-03/answers/exercise-03-explain-the-score
