"""Given code for exercise 1: cells 2 and 4 run it. You do not need to read it.

It holds get_score, the function the course wrote on Tuesday, word for word, with the same four names
it reads: ENDPOINT_URL, token, COLUMNS and TIMEOUT_SECONDS (30 seconds, the course's choice). Cell 2
connects it to the endpoint you name and sends one call to wake the endpoint. Cell 4 sends the burst:
twenty calls with get_score, each with one made-up return from course.returns.model_train, three of
them broken on purpose. It changes no table and no endpoint setting.
"""
from __future__ import annotations

import time
from contextlib import contextmanager
from datetime import datetime, timezone
from typing import Any, Iterator
from unittest import mock

import requests

FEATURES = ["filing_status", "wages_amt", "taxable_interest_amt", "other_income_amt", "total_income", "agi_amt",
            "deduction_amt", "deduction_missing", "total_tax_amt", "withholding_amt", "tax_to_agi", "deduction_to_agi"]

ENDPOINT_URL = ""
token = ""
COLUMNS = list(FEATURES)
TIMEOUT_SECONDS = 30

# The three broken calls, by their place in the burst, and how each is broken.
BROKEN = {4: "a wrong token", 11: "a required field left out", 17: "a timeout far too short"}
WRONG_TOKEN = "not-the-class-token"  # made up: no endpoint accepts it
FIELD_LEFT_OUT = "agi_amt"
TOO_SHORT_SECONDS = 0.001

CASES: list[list[float]] = []
ENDPOINT = ""


def get_score(case: list) -> Any:
    """Send one return to the endpoint and return its score, or 'no score now' when the call fails.

    Args:
        case: one return's values, in the order of COLUMNS.

    Returns:
        The first value under predictions in the response; 'no score now' on a timeout or on any
        status code other than 200.
    """
    try:
        r = requests.post(
            ENDPOINT_URL,
            headers={'Authorization': f'Bearer {token}'},
            json={'dataframe_split': {'columns': COLUMNS, 'data': [case]}},
            timeout=TIMEOUT_SECONDS,
        )
    except requests.exceptions.Timeout:
        return 'no score now'
    if r.status_code != 200:
        return 'no score now'
    return r.json()['predictions'][0]


def connect(spark: Any, endpoint_name: str, host: str, secret_token: str) -> str:
    """Point get_score at the endpoint, and load twenty made-up returns to send.

    Args:
        spark: the notebook's Spark session.
        endpoint_name: the endpoint's name, as the Serving page shows it.
        host: the workspace's address, with no https:// before it.
        secret_token: the class's token, read from the secret by cell 2.

    Returns:
        The address get_score now calls.
    """
    global ENDPOINT_URL, token, CASES, ENDPOINT
    ENDPOINT = endpoint_name
    ENDPOINT_URL = f"https://{host}/serving-endpoints/{endpoint_name}/invocations"
    token = secret_token
    train = spark.table("course.returns.model_train").limit(20).toPandas()
    train["deduction_missing"] = train["deduction_amt"].isna().astype(int)  # 1 where the deduction is empty
    CASES = train[FEATURES].fillna(0).astype(float).values.tolist()          # an empty amount read as 0
    return ENDPOINT_URL


def wake() -> str:
    """Send one call that is not broken, so that an endpoint that scaled to zero starts again.

    Returns:
        The line cell 2 prints.
    """
    if get_score(CASES[0]) == 'no score now':
        return ("No score yet. The endpoint can be waking from scale to zero. "
                "Wait one minute, then run cell 2 again.")
    return f"{ENDPOINT} answered: a score came back. You can go on."


@contextmanager
def _watch() -> Iterator[dict]:
    """Note the status code of each response get_score receives, without changing the call."""
    seen: dict = {"status": None}
    post = requests.post

    def noting(*args: Any, **kwargs: Any) -> Any:
        r = post(*args, **kwargs)
        seen["status"] = r.status_code
        return r

    with mock.patch.object(requests, "post", noting):
        yield seen


def _one_call(n: int) -> dict:
    """Send call n of the burst with get_score, broken as BROKEN says, and return what happened."""
    global token, COLUMNS, TIMEOUT_SECONDS
    saved = (token, COLUMNS, TIMEOUT_SECONDS)
    case = list(CASES[(n - 1) % len(CASES)])
    kind = BROKEN.get(n)
    if kind == "a wrong token":
        token = WRONG_TOKEN
    elif kind == "a required field left out":
        place = COLUMNS.index(FIELD_LEFT_OUT)
        COLUMNS = COLUMNS[:place] + COLUMNS[place + 1:]
        case = case[:place] + case[place + 1:]
    elif kind == "a timeout far too short":
        TIMEOUT_SECONDS = TOO_SHORT_SECONDS
    try:
        with _watch() as seen:
            result = get_score(case)
    finally:
        token, COLUMNS, TIMEOUT_SECONDS = saved
    return {"call": n, "broken": kind, "status": seen["status"], "score_back": result != 'no score now'}


def send_burst() -> dict:
    """Wait for the next minute to start, then send the twenty calls, so they fall in one minute.

    Returns:
        The burst's record: the endpoint, the minute (UTC), get_score's timeout and one entry per call.
    """
    now = time.time()
    time.sleep(60 - now % 60 + 0.5)  # the start of the next minute, so all twenty calls fall in it
    start = datetime.now(timezone.utc)
    calls = [_one_call(n) for n in range(1, 21)]
    end = datetime.now(timezone.utc)
    return {"endpoint": ENDPOINT, "start": f"{start:%H:%M:%S}", "end": f"{end:%H:%M:%S}",
            "minute": f"{start:%H:%M}", "timeout_s": TIMEOUT_SECONDS, "calls": calls}


def describe(burst: dict) -> str:
    """Return what cell 4 prints: the three broken calls, the other seventeen, and the minute to read."""
    lines = [f"The burst went to {burst['endpoint']} from {burst['start']} to {burst['end']} UTC."]
    for c in burst["calls"]:
        if c["broken"]:
            got = f"status {c['status']}" if c["status"] is not None else "no response"
            back = "a score" if c["score_back"] else "no score now"
            lines.append(f"Call {c['call']} ({c['broken']}): {got}, {back}.")
    others = [c for c in burst["calls"] if not c["broken"]]
    good = [c for c in others if c["status"] == 200 and c["score_back"]]
    if len(good) == len(others):
        lines.append(f"The other {len(others)} calls: status 200 each time, and get_score returned a score.")
    else:
        bad = ", ".join(f"call {c['call']}: {c['status'] or 'no response'}" for c in others if c not in good)
        lines.append(f"The other {len(others)} calls: {len(good)} returned a score. No score for {bad}.")
    lines.append(f"Read the Metrics tab at the minute {burst['minute']} UTC.")
    return "\n".join(lines)
