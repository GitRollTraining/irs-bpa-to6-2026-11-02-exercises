#!/bin/sh
# Exercise 2's answer, checked with no Databricks and no model call:
#   sh week-05/day-01/answers/exercise-02-serve-your-champion/commands.sh
# Run it from the course folder. It runs the exercise's check on the notebook's starting values
# (no version typed, no endpoint: it prints Not yet), then on the kept answer, values.json beside
# this file (it prints Done:). The endpoint's facts in values.json are the ones the workspace run of
# 2026-12-01 read back (decisions.md, Where it ran), with the course's placeholder schema learner_NN.
# In Databricks, the notebook's cell 5 runs the same check against the live endpoint.
set -e
python3 week-05/day-01/exercise-02-serve-your-champion/check.py --start
python3 week-05/day-01/exercise-02-serve-your-champion/check.py week-05/day-01/answers/exercise-02-serve-your-champion/values.json
