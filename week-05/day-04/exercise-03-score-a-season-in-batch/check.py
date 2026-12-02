"""The done check for exercise 3. In Databricks, cell 6 of the notebook runs it: it counts the rows of
the season and of your table of scores, works out the change of the feature in cell 4 from the
season, and reads your prediction in cell 2, your sentence in cell 4 and your count in cell 5.
Without Databricks, from the course folder:

    python3 week-05/day-04/exercise-03-score-a-season-in-batch/check.py <facts.json>

reads the same facts from a JSON file. No model and no endpoint is called.
"""
import json
import re
import sys
from pathlib import Path

COLUMNS = ["case_id", "tax_year", "predicted", "probability_yes"]
FEATURES = ["filing_status", "wages_amt", "taxable_interest_amt", "other_income_amt", "total_income", "agi_amt",
            "deduction_amt", "deduction_missing", "total_tax_amt", "withholding_amt", "tax_to_agi", "deduction_to_agi"]
PLACEHOLDER = "NN"  # learner_NN, as the course gives cell 3


def numbers_in(text: str) -> list[float]:
    """Return each number in text as a share: 60% and 60 percent give 0.6, 0.6 gives 0.6."""
    out = []
    for value, percent in re.findall(r"(\d+(?:\.\d+)?)\s*(%|percent|per cent)?", text.replace(",", "")):
        out.append(float(value) / 100 if percent else float(value))
    return out


def names_the_share(text: str, share: float) -> bool:
    """Return True when text holds a number within 0.1 of the share's size, its sign left out.

    A text with the word "times" may give the ratio instead: 1.6 times for a share of 0.6.
    """
    ratio = "times" in text.lower()
    return any(abs(n - abs(share)) <= 0.1 or (ratio and abs(n - (1 + share)) <= 0.1) for n in numbers_in(text))


def is_number(value: object) -> bool:
    """Return True for an int or a float, not True or False."""
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def left(f: dict) -> list[str]:
    """Return what is left: one line for each thing that is not yet right.

    Args:
        f: the facts: season_rows (rows of the season), expected_rows (cell 2), schema, table (your
            table of scores, or None when it does not exist), table_rows, table_columns, feature,
            share (the feature's 2022 change as a share of its 2020 and 2021 average), in_2022
            (cell 4), compared (cell 5's five returns), agree and why (cell 5).

    Returns:
        One line per problem; an empty list when the exercise is done.
    """
    out = []
    if not is_number(f.get("expected_rows")):
        out.append("In cell 2, type the number of rows you expect cell 3 to score, in place of None. Step 2.")
    schema = str(f.get("schema", "")).strip()
    if not schema or PLACEHOLDER in schema:
        out.append("In the first line of cell 3, type your schema, such as learner_07, then run cell 3. Step 3.")
    elif f.get("table_rows") is None:
        out.append(f"Your table {f.get('table')} is not there yet. In cell 3, type the two lines of step 3 "
                   "in place of None, then run cell 3. Step 3.")
    elif list(f.get("table_columns") or []) != COLUMNS:
        out.append(f"Your table should have the columns {', '.join(COLUMNS)}. Run cell 3 again as the course "
                   "gives it, with the two lines of step 3. Step 3.")
    elif f["table_rows"] != f["season_rows"]:
        out.append(f"Your table holds {f['table_rows']} rows, and the season holds {f['season_rows']}. Score every "
                   "row: model.transform(rows), then run cell 3 again. Step 3.")
    feature = str(f.get("feature", "")).strip()
    in_2022 = str(f.get("in_2022", "")).strip()
    if feature not in FEATURES:
        out.append("In cell 4, type a feature between the quotes, such as withholding_amt. Step 4.")
    elif not in_2022:
        out.append("In cell 4, write in in_2022 whether 2022 differs, and by about how much. Step 4.")
    elif f.get("share") is not None and not names_the_share(in_2022, f["share"]):
        out.append(f"In in_2022, give the size of the change of {feature}: the 2022 average minus the 2020 and "
                   "2021 average, divided by the 2020 and 2021 average, such as 0.25 or 25%. Step 4.")
    compared = f.get("compared") or []
    agree = f.get("agree")
    if len(compared) != 5:
        out.append("In the first line of cell 5, type your endpoint's name, then run cell 5. You should see five returns. Step 5.")
    elif not (is_number(agree) and agree == int(agree) and 0 <= agree <= 5):
        out.append("In cell 5, type how many of the five returns agree, a number from 0 to 5, in place of None. Step 5.")
    elif agree != sum(1 for c in compared if str(c["twin"]) == str(c["endpoint"])):
        out.append(f"Cell 5's lines do not show {int(agree)} returns with the same label from the twin and the "
                   "endpoint. Count again. A return with no score now does not agree. Step 5.")
    if not str(f.get("why", "")).strip():
        out.append("In cell 5, write one sentence in why: why can the two models disagree? Step 5.")
    return out


def report(f: dict) -> str:
    """Return what the check cell prints: Done, or Not yet with each thing left."""
    out = left(f)
    if not out:
        return (f"Done: {f['table_rows']} rows scored into {f['table']}, {f['feature']} compared by tax year, "
                f"and {int(f['agree'])} of 5 returns agree with the endpoint.")
    return "\n".join([f"Not yet: {len(out)} left."] + ["- " + item for item in out])


def facts(g: dict) -> dict:
    """Return the facts the check reads, from the notebook's values (cell 6 passes them).

    It counts rows and works out averages with Spark, on the cluster: nothing goes into pandas.
    """
    from pyspark.sql import functions as F

    spark, season = g["spark"], g["season"]
    schema = str(g.get("schema", "")).strip()
    f = {"season_rows": spark.table(season.SEASON).count(), "expected_rows": g.get("expected_rows"),
         "schema": schema, "table": season.scores_table(schema), "table_rows": None, "table_columns": None,
         "feature": g.get("feature", ""), "share": None, "in_2022": g.get("in_2022", ""),
         "compared": g.get("compared", []), "agree": g.get("agree"), "why": g.get("why", "")}
    if schema and PLACEHOLDER not in schema:
        try:
            table = spark.table(f["table"])
            f["table_columns"], f["table_rows"] = table.columns, table.count()
        except Exception:  # the table is not there yet
            pass
    feature = str(f["feature"]).strip()
    if feature in FEATURES:
        rows = season.as_the_model_reads(spark.table(season.SEASON))
        new = F.col("tax_year") == season.NEW_SEASON
        before, after = rows.agg(F.avg(F.when(~new, F.col(feature))), F.avg(F.when(new, F.col(feature)))).first()
        f["share"] = (after - before) / before if before else 0.0
    return f


def in_notebook(g: dict) -> str:
    """Return what the check cell prints, from the notebook's values (cell 6 passes them)."""
    return report(facts(g))


if __name__ == "__main__":
    print(report(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))))
