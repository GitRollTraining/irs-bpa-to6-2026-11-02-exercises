"""For the trainer, before class: build course.returns.season_returns, the season of exercise 3.

The course made up this table. It holds 1,000,000 returns in the columns of course.returns.model_train,
for the tax years 2020, 2021 and 2022, one third each. The returns of 2020 and 2021 carry the label
exam_changed_tax ("yes" or "no"); the returns of 2022, the new season, have no label yet. The label
depends on the features through a logistic formula, so that a model can learn something: a return
whose withholding falls short of its tax, whose deduction is empty, or whose other income is high is
more often "yes". In 2022, withholding_amt is multiplied by 1.6, the same change that Thursday's
replayed batch carries.

It is written in Spark alone, with fixed seeds, so that every run gives the same rows: no pandas.

In a Databricks notebook cell, from the course's Git folder:

    import sys
    sys.path.insert(0, "<this folder, from the notebook's folder>")
    import make_season_returns
    make_season_returns.write(spark)

Run it once; it replaces the table. It takes about a minute on the class's compute.
"""
from pyspark.sql import DataFrame, SparkSession
from pyspark.sql import functions as F

TABLE = "course.returns.season_returns"
ROWS = 1_000_000
PARTITIONS = 8          # fixed, as rand() with a seed gives the same values only on the same partitions
FIRST_CASE_ID = 5_000_000
NEW_SEASON = 2022
FACTOR = 1.6            # the change in withholding_amt in 2022, as in the replayed batch


def build(spark: SparkSession, rows: int = ROWS) -> DataFrame:
    """Return the made-up season as a Spark DataFrame, in the columns of course.returns.model_train.

    Args:
        spark: the notebook's Spark session.
        rows: how many returns to make.

    Returns:
        A DataFrame with case_id, tax_year, the amounts of Form 1040, the two ratios and exam_changed_tax.
    """
    u = lambda seed: F.rand(seed)  # noqa: E731  a uniform number between 0 and 1, fixed by its seed
    df = (spark.range(0, rows, 1, PARTITIONS)
          .withColumn("case_id", F.col("id") + F.lit(FIRST_CASE_ID))
          .withColumn("tax_year", (F.lit(2020) + F.col("id") % 3).cast("int"))
          .withColumn("u_status", u(101))
          .withColumn("filing_status", F.when(F.col("u_status") < 0.25, 1)
                      .when(F.col("u_status") < 0.75, 2).otherwise(4).cast("int"))
          .withColumn("wages_amt", F.round(F.exp(F.lit(10.8) + F.lit(0.5) * F.randn(102)), 0))
          .withColumn("taxable_interest_amt", F.round(-600 * F.log(F.lit(1.0) - u(103)), 0))
          .withColumn("other_income_amt", F.round(-4000 * F.log(F.lit(1.0) - u(104)), 0))
          .withColumn("total_income", F.col("wages_amt") + F.col("taxable_interest_amt") + F.col("other_income_amt"))
          .withColumn("agi_amt", F.round(F.col("total_income") * (F.lit(0.9) + F.lit(0.1) * u(105)), 0))
          .withColumn("u_deduction", u(106))
          .withColumn("deduction_amt", F.when(F.col("u_deduction") < 0.06, F.lit(None).cast("double"))
                      .otherwise(F.round(F.lit(12000) + F.lit(18000) * u(107), 0)))
          .withColumn("total_tax_amt", F.round(F.greatest(F.col("agi_amt") - F.coalesce("deduction_amt", F.lit(0.0)),
                                                          F.lit(0.0)) * (F.lit(0.08) + F.lit(0.06) * u(108)), 0))
          .withColumn("withholding_amt", F.round(F.col("total_tax_amt") * (F.lit(0.7) + F.lit(0.5) * u(109)), 0)))
    # The label: a logistic formula of the features, drawn once per return.
    short = (F.col("total_tax_amt") - F.col("withholding_amt")) / F.greatest(F.col("total_tax_amt"), F.lit(1.0))
    z = (F.lit(-1.2) + F.lit(4.0) * short + F.lit(1.5) * F.col("deduction_amt").isNull().cast("double")
         + F.lit(0.00025) * (F.col("other_income_amt") - F.lit(4000)))
    df = (df.withColumn("p_yes", F.lit(1.0) / (F.lit(1.0) + F.exp(-z)))
          .withColumn("u_label", u(110))
          .withColumn("exam_changed_tax", F.when(F.col("tax_year") == NEW_SEASON, F.lit(None).cast("string"))
                      .when(F.col("u_label") < F.col("p_yes"), F.lit("yes")).otherwise(F.lit("no")))
          # the new season: withholding multiplied by 1.6, after the label was drawn
          .withColumn("withholding_amt", F.when(F.col("tax_year") == NEW_SEASON,
                                                F.round(F.col("withholding_amt") * FACTOR, 0))
                      .otherwise(F.col("withholding_amt")))
          .withColumn("tax_to_agi", F.round(F.col("total_tax_amt") / F.col("agi_amt"), 4))
          .withColumn("deduction_to_agi", F.round(F.col("deduction_amt") / F.col("agi_amt"), 4)))
    return df.select("case_id", "tax_year", "filing_status", "wages_amt", "taxable_interest_amt", "other_income_amt",
                     "total_income", "agi_amt", "deduction_amt", "total_tax_amt", "withholding_amt", "tax_to_agi",
                     "deduction_to_agi", "exam_changed_tax")


def write(spark: SparkSession) -> None:
    """Build the season and write it as course.returns.season_returns, replacing the table."""
    season = build(spark)
    season.write.mode("overwrite").option("overwriteSchema", "true").saveAsTable(TABLE)
    counts = {r["tax_year"]: r["count"] for r in spark.table(TABLE).groupBy("tax_year").count().collect()}
    print(f"{TABLE}: {sum(counts.values())} returns, by tax year {dict(sorted(counts.items()))}; "
          f"withholding_amt multiplied by {FACTOR} in {NEW_SEASON}.")
