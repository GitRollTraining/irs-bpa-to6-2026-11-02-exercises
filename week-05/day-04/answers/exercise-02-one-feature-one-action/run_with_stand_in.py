"""For the course team: run exercise 2's notebook cells in order, with the stand-in for Spark.

From the course folder, with pandas installed (Databricks has it; the course's .venv does not):

    python3 week-05/day-04/answers/exercise-02-one-feature-one-action/run_with_stand_in.py <notebook>

<notebook> is the exercise's exercise.ipynb (it ends in Not yet) or this folder's (it ends in Done:).
The cells run in the exercise's folder, as in Databricks, where the notebook's folder holds drift.py
and check.py. No table, endpoint or model is used.
"""
import contextlib
import io
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXERCISE = HERE.parents[1] / "exercise-02-one-feature-one-action"
sys.path.insert(0, str(HERE))
import stand_in  # noqa: E402

notebook = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
os.chdir(EXERCISE)
space = {"spark": stand_in.Spark()}
for cell in notebook["cells"]:
    if cell["cell_type"] != "code":
        continue
    source = "".join(cell["source"])
    printed = io.StringIO()
    with contextlib.redirect_stdout(printed):
        exec(compile(source, cell["id"], "exec"), space)  # noqa: S102  the course's own cells
    lines = printed.getvalue().rstrip("\n").splitlines()
    print(f"--- {source.splitlines()[0]}  ({len(lines)} lines)")
    print("\n".join(lines))
