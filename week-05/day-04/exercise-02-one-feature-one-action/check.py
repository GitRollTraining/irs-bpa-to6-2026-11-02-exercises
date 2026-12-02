"""The done check for exercise 2. In Databricks, cell 5 of the notebook runs it: it works out each
feature's two averages from the two tables, as cell 3 does, and reads your prediction in cell 2 and
your record in cell 4. Without Databricks, from the course folder:

    python3 week-05/day-04/exercise-02-one-feature-one-action/check.py <facts.json>

reads the same facts from a JSON file. No model is called.
"""
import json
import re
import sys
from pathlib import Path

ACTIONS = {"retrain", "roll back", "accept"}


def moved_most(averages: dict) -> str:
    """Return the feature whose batch average is furthest from its training average, as a share of it.

    Args:
        averages: each feature's (training average, batch average).

    Returns:
        The feature's name.
    """
    def share(item: tuple) -> float:
        train, batch = item[1]
        return abs(batch - train) / abs(train) if train else 0.0
    return max(averages.items(), key=share)[0]


def near(typed: object, value: float, places: int) -> bool:
    """Return True when typed is a number within one unit of the last decimal place of value."""
    try:
        return abs(float(typed) - value) <= 10 ** -places + 1e-9
    except (TypeError, ValueError):
        return False


def left(f: dict) -> list[str]:
    """Return what is left: one line for each thing that is not yet right.

    Args:
        f: the facts: averages (each feature's training and batch average, unrounded), prediction
            (cell 2) and record (cell 4: feature, training_average, batch_average, change, action,
            reason, name, date).

    Returns:
        One line per problem; an empty list when the exercise is done.
    """
    out = []
    r, averages = f["record"], f["averages"]
    prediction = str(f.get("prediction", "")).strip().lower()
    if prediction not in {"close", "apart"}:  # either word passes: a prediction is not graded for being right
        out.append("In cell 2, type close or apart. Step 2.")
    feature = str(r.get("feature", "")).strip()
    if feature not in averages:
        out.append("In cell 4, type the feature that moved, as cell 1 lists it. Step 3.")
    elif feature != moved_most(averages):
        out.append(f"The two averages of {feature} are close, and close averages say little. "
                   "Go down cell 1's list in cell 3. Record the one feature whose share stands far from the others. Step 3.")
    else:
        train, batch = round(averages[feature][0], 3), round(averages[feature][1], 3)
        if not (near(r.get("training_average"), train, 3) and near(r.get("batch_average"), batch, 3)):
            out.append("In cell 4, copy the two averages as cell 3 printed them for this feature. Step 4.")
        if not near(r.get("change"), round(batch - train, 3), 2):
            out.append("In cell 4, copy the change as cell 3 printed it, with its sign. Step 4.")
    action = " ".join(str(r.get("action", "")).lower().split()).replace("rollback", "roll back")
    if action not in ACTIONS:
        out.append("In cell 4, type one action: retrain, roll back or accept. Step 4.")
    elif action == "retrain":
        out.append("Retrain fits when you have newer data with answers. No true answers exist yet for the "
                   "returns in the batch. Step 4.")
    elif action == "roll back":
        out.append("Roll back fits when the trouble started with a version you just promoted. Version 1 is the "
                   "version in use, and no new version was promoted after the batch's requests came in. Step 4.")
    if len(str(r.get("reason", "")).split()) < 8:
        out.append("In cell 4, write the reason in one or two sentences. Step 4.")
    if not str(r.get("name", "")).strip():
        out.append("In cell 4, type your name. Step 4.")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(r.get("date", "")).strip()):
        out.append("In cell 4, type the date in the form 2026-12-10. Step 4.")
    return out


def report(f: dict) -> str:
    """Return what the check cell prints: Done, or Not yet with each thing left."""
    out = left(f)
    if not out:
        r = f["record"]
        return f"Done: your record names {r['feature']}, its change {r['change']}, and the action accept."
    return "\n".join([f"Not yet: {len(out)} left."] + ["- " + item for item in out])


def in_notebook(g: dict) -> str:
    """Return what the check cell prints, from the notebook's values (cell 5 passes them)."""
    train, batch, features = g["train"], g["batch"], g["drift"].FEATURES
    averages = {name: (float(train[name].mean()), float(batch[name].mean())) for name in features}
    return report({"averages": averages, "prediction": g.get("prediction", ""), "record": g.get("record", {})})


if __name__ == "__main__":
    print(report(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))))
