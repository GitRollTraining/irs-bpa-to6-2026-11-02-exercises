#!/bin/sh
# Exercise 1's answer, checked with no Databricks and no model call:
#   sh week-05/day-03/answers/exercise-01-promote-and-roll-back/commands.sh
# Run it from the course folder. It runs the exercise's check on the notebook's starting values
# (nothing typed in cell 5, version 2 not registered: it prints Not yet), then on the kept answer,
# values.json beside this file (it prints Done:). The facts in values.json are what a finished
# exercise leaves in the workspace, with the course's placeholder schema learner_NN; they were not
# read back from a workspace run (decisions.md, Where it ran).
# In Databricks, the notebook's cell 7 runs the same check against the registry and the endpoint.
set -e
python3 week-05/day-03/exercise-01-promote-and-roll-back/check.py --start
python3 week-05/day-03/exercise-01-promote-and-roll-back/check.py week-05/day-03/answers/exercise-01-promote-and-roll-back/values.json
