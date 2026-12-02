#!/bin/sh
# Exercise 1's answer, checked with no Databricks and no model call:
#   sh week-05/day-01/answers/exercise-01-register-your-model/commands.sh
# Run it from the course folder. It runs the exercise's check on the notebook's starting values
# (nothing typed, no alias: it prints Not yet), then on the kept answer, values.json beside this file
# (it prints Done:). The run ID and the alias in values.json are the ones a local stand-in run of
# 2026-12-02 read back from its registry (decisions.md, Where it ran), with the course's placeholder
# schema learner_NN. In Databricks, the notebook's cell 6 runs the same check against the registry.
set -e
python3 week-05/day-01/exercise-01-register-your-model/check.py --start
python3 week-05/day-01/exercise-01-register-your-model/check.py week-05/day-01/answers/exercise-01-register-your-model/values.json
