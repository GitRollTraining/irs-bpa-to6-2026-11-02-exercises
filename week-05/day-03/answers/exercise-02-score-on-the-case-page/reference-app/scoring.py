"""Ask the served model for a case's score."""
import os
from typing import Any

import requests

ENDPOINT_URL = os.environ.get("ENDPOINT_URL", "")
token = os.environ.get("ENDPOINT_TOKEN", "")
TIMEOUT_SECONDS = 30  # the course's choice

# The model's input fields, in order.
COLUMNS = [
    "filing_status",
    "wages_amt",
    "taxable_interest_amt",
    "other_income_amt",
    "total_income",
    "agi_amt",
    "deduction_amt",
    "deduction_missing",
    "total_tax_amt",
    "withholding_amt",
    "tax_to_agi",
    "deduction_to_agi",
]

# ===== Paste your get_score function below this line. =====
def get_score(case: list) -> object:
    """Send one case to the endpoint.

    Args:
        case: The case's values, in the order of COLUMNS.

    Returns:
        The endpoint's score, or 'no score now' when the call fails.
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

# ===== Paste your get_score function above this line. =====


def case_values(case: dict[str, Any]) -> list[Any]:
    """Return the case's values in the order of COLUMNS.

    Args:
        case: One case.

    Returns:
        The values.
    """
    return [case["features"][name] for name in COLUMNS]


def score_for(case: dict[str, Any]) -> Any:
    """Return the score that the case page shows.

    Args:
        case: One case.

    Returns:
        What get_score returns, or "no score now".
    """
    if "get_score" not in globals():
        print("scoring.py has no get_score function yet.")
        return "no score now"
    if not ENDPOINT_URL:
        print("ENDPOINT_URL is not set.")
        return "no score now"
    return get_score(case_values(case))  # noqa: F821 (you paste get_score above)
