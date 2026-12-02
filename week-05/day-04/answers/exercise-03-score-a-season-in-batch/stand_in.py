"""For the course team: a stand-in for the class's workspace, so that exercise 3's notebook runs without Databricks.

It runs real Spark (PySpark 3.5.3) on this computer. The course made up every value here:

- the season is make_season_returns.build(), all 1,000,000 rows, kept as a temporary view;
- three-part names (course.returns.season_returns, course.<schema>.season_scores) do not exist in a
  local Spark session, so season.SEASON and season.scores_table are pointed at local names;
- saveAsTable needs Hadoop's winutils on Windows, so here it keeps the scored rows in memory as a
  temporary view (cached, then counted, so the rows are still scored at the write, as in Databricks);
- dbutils.secrets.get returns a made-up token, and no endpoint is called: get_score returns the label
  of a stand-in for the endpoint, the week 4 scikit-learn pipeline, make_pipeline(StandardScaler(),
  LogisticRegression()), fitted on 1,000 labelled rows of the season. Only those 1,000 rows go into
  pandas, and only here.

    uv run --python 3.12 --with pyspark==3.5.3 --with pandas --with requests --with scikit-learn --with setuptools python run_with_stand_in.py <notebook>
"""
from __future__ import annotations

import os
import sys
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
EXERCISE = HERE.parents[1] / "exercise-03-score-a-season-in-batch"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(EXERCISE))
os.environ.setdefault("PYSPARK_PYTHON", sys.executable)

import make_season_returns  # noqa: E402
import season  # noqa: E402

LOCAL_SEASON = "season_returns"
STAND_IN_TOKEN = "made-up-token"


class Secrets:
    """A stand-in for dbutils.secrets: get() returns a made-up token."""

    def get(self, scope: str, key: str) -> str:
        """Return the made-up token for the course's scope and key."""
        assert (scope, key) == ("course-week-05", "endpoint-token"), (scope, key)
        return STAND_IN_TOKEN


class DBUtils:
    """A stand-in for the notebook's dbutils: secrets only."""

    secrets = Secrets()


def spark_session() -> Any:
    """Return a local Spark session with the season as a view, and the stand-ins in place."""
    from pyspark.sql import DataFrameWriter, SparkSession

    spark = (SparkSession.builder.master("local[*]").appName("exercise-03-stand-in")
             .config("spark.sql.shuffle.partitions", "8").config("spark.ui.enabled", "false")
             .config("spark.driver.memory", "4g").getOrCreate())
    spark.sparkContext.setLogLevel("ERROR")
    spark.conf.set("spark.databricks.workspaceUrl", "stand-in.local")

    def save_as_table(self: Any, name: str, *args: Any, **kwargs: Any) -> None:
        """Keep the rows in memory as a view of that name, scored now (cache, then count)."""
        frame = self._df.cache()
        frame.count()
        frame.createOrReplaceTempView(name)

    DataFrameWriter.saveAsTable = save_as_table
    season.SEASON = LOCAL_SEASON
    season.scores_table = lambda schema: f"{schema}_season_scores"
    return spark


def make_season(spark: Any) -> float:
    """Build the 1,000,000 rows of the season as a cached view, and return the seconds it took."""
    import time

    start = time.time()
    frame = make_season_returns.build(spark).cache()
    frame.count()
    frame.createOrReplaceTempView(LOCAL_SEASON)
    return round(time.time() - start, 1)


def stand_in_endpoint(spark: Any) -> None:
    """Point season.get_score at a stand-in for the endpoint, fitted on 1,000 labelled rows."""
    from pyspark.sql import functions as F
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler

    sample = (season.as_the_model_reads(spark.table(LOCAL_SEASON), label=True)
              .filter(F.col(season.LABEL).isNotNull()).orderBy("case_id").limit(1000).toPandas())  # 1,000 rows only
    model = make_pipeline(StandardScaler(), LogisticRegression()).fit(sample[season.FEATURES], sample[season.LABEL])

    def get_score(case: list) -> Any:
        """Return the stand-in endpoint's label for one return, as the real endpoint returns predictions[0]."""
        import pandas as pd

        assert season.token == STAND_IN_TOKEN and season.ENDPOINT_URL.startswith("https://stand-in.local/")
        return model.predict(pd.DataFrame([case], columns=season.COLUMNS))[0]

    season.get_score = get_score
