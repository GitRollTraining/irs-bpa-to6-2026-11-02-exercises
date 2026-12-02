#!/bin/sh
# Exercise 1's answer, checked with no Databricks, no endpoint and no model call:
#   sh week-05/day-04/answers/exercise-01-twenty-calls-your-verdict/commands.sh
# Run it from the course folder. It runs the exercise's check on the notebook's starting values (no
# prediction, no burst, no verdict: it prints Not yet), then on the kept answer, values.json beside
# this file (it prints Done:). The burst's record in values.json is the stubbed run's of 2026-12-02
# (decisions.md, Where it ran); the four screen numbers are a stand-in reading, made up, until a
# trainer's run in the class workspace replaces them.
set -e
python3 week-05/day-04/exercise-01-twenty-calls-your-verdict/check.py --start
python3 week-05/day-04/exercise-01-twenty-calls-your-verdict/check.py week-05/day-04/answers/exercise-01-twenty-calls-your-verdict/values.json
