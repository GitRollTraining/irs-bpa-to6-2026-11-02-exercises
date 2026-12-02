"""For the course team: run exercise 3's notebook cells in order, on real Spark, with the stand-in workspace.

From this folder, with Java 17 or 21 installed:

    uv run --python 3.12 --with pyspark==3.5.3 --with pandas --with requests --with scikit-learn --with setuptools python run_with_stand_in.py <notebook> [<facts.json>]

<notebook> is the exercise's exercise.ipynb (it ends in Not yet) or this folder's (it ends in Done:).
setuptools gives PySpark 3.5's MLlib the distutils module that Python 3.12 no longer has. The cells
run in the exercise's folder, as in Databricks, where the notebook's folder holds season.py and
check.py. With <facts.json>, it also writes the facts that cell 6 checked, for commands.sh. No
Databricks table, endpoint or model is used (stand_in.py says what stands in for each).
"""
import contextlib
import io
import json
import os
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import stand_in  # noqa: E402

notebook = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
os.chdir(stand_in.EXERCISE)
spark = stand_in.spark_session()
print(f"--- stand-in: made the season's 1,000,000 rows in {stand_in.make_season(spark)} seconds")
stand_in.stand_in_endpoint(spark)
space = {"spark": spark, "dbutils": stand_in.DBUtils()}
for cell in notebook["cells"]:
    if cell["cell_type"] != "code":
        continue
    source = "".join(cell["source"])
    printed = io.StringIO()
    start = time.time()
    with contextlib.redirect_stdout(printed):
        exec(compile(source, cell["id"], "exec"), space)  # noqa: S102  the course's own cells
    lines = printed.getvalue().rstrip("\n").splitlines()
    print(f"--- {source.splitlines()[0]}  ({len(lines)} lines, {time.time() - start:.1f} s)")
    print("\n".join(lines))
if len(sys.argv) > 2:
    import check

    facts = check.facts(space)
    Path(sys.argv[2]).write_text(json.dumps(facts, indent=1, default=str) + "\n", encoding="utf-8")
