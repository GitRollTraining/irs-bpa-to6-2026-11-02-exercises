#!/bin/sh
# Exercise 3's answer, checked with no Databricks and no model or endpoint call:
#   sh week-05/day-04/answers/exercise-03-score-a-season-in-batch/commands.sh
# Run it from the course folder. It runs the exercise's check on the notebook's starting values
# (start.json: nothing typed; it prints Not yet), then on the kept answer (values.json; it prints
# Done:). Both files are the facts that cell 6 read when run_with_stand_in.py ran the two notebooks
# on real Spark with the course's made-up season (stand_in.py), not in the course workspace. In
# Databricks, the notebook's cell 6 runs the same check on the season and on your table.
set -e
python3 week-05/day-04/exercise-03-score-a-season-in-batch/check.py week-05/day-04/answers/exercise-03-score-a-season-in-batch/start.json
python3 week-05/day-04/exercise-03-score-a-season-in-batch/check.py week-05/day-04/answers/exercise-03-score-a-season-in-batch/values.json
