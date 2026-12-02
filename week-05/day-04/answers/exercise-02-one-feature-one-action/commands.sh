#!/bin/sh
# Exercise 2's answer, checked with no Databricks and no model call:
#   sh week-05/day-04/answers/exercise-02-one-feature-one-action/commands.sh
# Run it from the course folder. It runs the exercise's check on the notebook's starting values
# (start.json: nothing typed; it prints Not yet), then on the kept answer (values.json; it prints
# Done:). The averages in both files come from the course's made-up stand-in tables (stand_in.py),
# not from the course workspace. In Databricks, the notebook's cell 5 runs the same check on the
# two tables.
set -e
python3 week-05/day-04/exercise-02-one-feature-one-action/check.py week-05/day-04/answers/exercise-02-one-feature-one-action/start.json
python3 week-05/day-04/exercise-02-one-feature-one-action/check.py week-05/day-04/answers/exercise-02-one-feature-one-action/values.json
