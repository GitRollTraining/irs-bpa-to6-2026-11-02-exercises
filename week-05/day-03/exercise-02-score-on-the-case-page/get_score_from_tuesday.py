# Tuesday's get_score, supplied. Copy it into reference-app/scoring.py.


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
