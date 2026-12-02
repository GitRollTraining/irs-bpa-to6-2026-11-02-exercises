"""The done check for exercise 1. In Databricks, cell 6 of the notebook runs it on the notebook's
values: your prediction (cell 3), the burst's record (cell 4) and your verdict (cell 5). It reads no
screen and calls no endpoint: it checks that your verdict agrees with the numbers you read and with
what the burst sent. Without Databricks, from the course folder:

    python3 week-05/day-04/exercise-01-twenty-calls-your-verdict/check.py --start
    python3 week-05/day-04/exercise-01-twenty-calls-your-verdict/check.py <values.json>

reads the same values from a JSON file (or the notebook's starting values).
"""
import json
import re
import sys
from pathlib import Path

COUNTED = 2  # of the three broken calls, the ones that come back as a response with a 4xx or 5xx code
BROKEN = 3   # the calls broken on purpose: a fourth failure in the minute is one nobody caused
UNBROKEN = 17
START = {"counted_failures": None, "burst": None, "request_rate": None, "error_rate": None,
         "p50_ms": None, "p99_ms": None, "as_expected": "", "answering": ""}
NAMES = ["request_rate", "error_rate", "p50_ms", "p99_ms"]


def _number(v: object) -> float | None:
    """Return v as a number, or None when it is not one."""
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return None
    return float(v)


def _yes_no(v: object) -> str:
    """Return 'yes', 'no' or '' for what was typed."""
    return str(v or "").strip().lower()


def left(f: dict) -> list[str]:
    """Return what is left: one line for each thing that is not yet right.

    Args:
        f: the values: counted_failures, burst (the record cell 4 made, or None), request_rate,
            error_rate, p50_ms, p99_ms, as_expected and answering.

    Returns:
        One line per problem; an empty list when the exercise is done.
    """
    out = []
    if f.get("counted_failures") is None:
        out.append("In cell 3, type your prediction. Step 2.")
    elif f.get("counted_failures") != COUNTED:
        out.append("In cell 3, your number does not follow the two rules of step 2. Read them again. Then change it.")
    burst = f.get("burst")
    if not burst or len(burst.get("calls", [])) != 20:
        out.append("Run cell 4 to send the burst. Step 3.")
    # A learner's own endpoint is learner-NN-case-selection; any other name is the shared spare endpoint,
    # where other learners' calls fall in the same minute, so the screen's counts are not this burst's alone.
    shared = bool(burst) and not re.fullmatch(r"learner-\d+-case-selection", str(burst.get("endpoint", "")))
    v = {name: _number(f.get(name)) for name in NAMES}
    if v["request_rate"] is None or v["request_rate"] <= 0:
        out.append("In cell 5, type the request rate at the burst's minute. Step 4.")
    elif v["request_rate"] >= 1 and not shared:
        out.append(f"Your request rate is {f['request_rate']}. The screen shows calls a second, not a count. "
                   "Read the value at the burst's minute again. Step 4.")
    elif round(v["request_rate"] * 60) < UNBROKEN:
        out.append(f"Your request rate gives {round(v['request_rate'] * 60)} calls in the minute, fewer than the burst "
                   "sent. Find the point where the request rate jumps up, and read it again. Step 4.")
    if v["error_rate"] is None or v["error_rate"] < 0:
        out.append("In cell 5, type the error rate at that minute, 0 if none. Step 4.")
    elif (v["error_rate"] >= 1 and not shared) or (v["request_rate"] and v["error_rate"] > v["request_rate"]):
        out.append(f"Your error rate is {f['error_rate']}. It is failed calls a second, and it cannot be more "
                   "than the request rate. Read it again. Step 4.")
    if v["p50_ms"] is None or v["p99_ms"] is None or v["p50_ms"] <= 0 or v["p99_ms"] < v["p50_ms"]:
        out.append("In cell 5, type P50 and P99. P99 is never less than P50. Step 4.")
    if out:  # the two answers cannot be judged yet; name each one still empty
        for name in ("as_expected", "answering"):
            if _yes_no(f.get(name)) not in ("yes", "no"):
                out.append(f"In cell 5, type yes or no for {name}. Step 5.")
        return out
    seen = round(v["error_rate"] * 60)  # failed calls in the minute: the rate times 60
    expected = "yes" if seen == COUNTED else "no"
    if shared and _yes_no(f.get("as_expected")) not in ("yes", "no"):
        out.append("In cell 5, type yes or no for as_expected. Step 5.")
    elif not shared and _yes_no(f.get("as_expected")) != expected:
        out.append("In cell 5, as_expected does not agree with the failed calls that cell 5 prints. "
                   "Use its row in the table of step 5.")
    others = [c for c in burst["calls"] if not c.get("broken")]
    all_scored = all(c.get("status") == 200 and c.get("score_back") for c in others)
    in_time = v["p99_ms"] < burst.get("timeout_s", 30) * 1000
    answering = "yes" if all_scored and (shared or seen <= BROKEN) and in_time else "no"  # the prediction plays no part
    if _yes_no(f.get("answering")) != answering:
        out.append("In cell 5, answering does not agree with cell 4 and cell 5. Use the three rules in step 5.")
    return out


def report(f: dict) -> str:
    """Return what the check cell prints: Done, or Not yet with each thing left."""
    out = left(f)
    if not out:
        return (f"Done: your prediction and your verdict (answering: {_yes_no(f['answering'])}) agree with "
                f"your screen's numbers.")
    return "\n".join([f"Not yet: {len(out)} left."] + ["- " + item for item in out])


def in_notebook(g: dict) -> str:
    """Return what the check cell prints, from the notebook's values (cell 6 passes them)."""
    return report({name: g.get(name, START[name]) for name in START})


if __name__ == "__main__":
    given = START if sys.argv[1:] == ["--start"] else json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(report(given))
