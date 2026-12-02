#!/bin/sh
# Exercise 1's answer, checked with no Databricks and no model call:
#   sh week-05/day-02/answers/exercise-01-call-from-python/commands.sh
# Run it from the course folder. It runs the exercise's check on the notebook's starting values
# (it prints Not yet), then on the kept answer, values.json beside this file (it prints Done:).
# values.json holds what the answer notebook's cells left when they ran against a stand-in endpoint
# on the author's computer (decisions.md, Where it ran); the status codes there are the stand-in's.
# In Databricks, the notebook's check cell runs the same check on the live endpoint's answers.
set -e
python3 week-05/day-02/exercise-01-call-from-python/check.py --start
python3 week-05/day-02/exercise-01-call-from-python/check.py week-05/day-02/answers/exercise-01-call-from-python/values.json
