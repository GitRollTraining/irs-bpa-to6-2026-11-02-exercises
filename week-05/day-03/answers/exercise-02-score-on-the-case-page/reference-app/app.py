"""The case workbench."""
from datetime import date

from flask import Flask, abort, render_template

import cases
import explain
import scoring

app = Flask(__name__)

# Change False to True to show the explanation beside the score.
SHOW_EXPLANATION = False


@app.template_filter("money")
def money(amount: int) -> str:
    """Format whole dollars for a page.

    Args:
        amount: Whole US dollars.

    Returns:
        The amount, such as "$12,250".
    """
    return f"${amount:,.0f}"


@app.route("/")
def case_list() -> str:
    """Show every case.

    Returns:
        The case list page.
    """
    all_cases = cases.case_list(cases.load_cases(), date.today())
    return render_template("list.html", cases=all_cases)


@app.route("/cases/<case_id>")
def case_page(case_id: str) -> str:
    """Show one case, with the served score.

    Args:
        case_id: The case number, such as "CS-2026-0002".

    Returns:
        The case page.

    Raises:
        NotFound: No case has this number.
    """
    case = cases.find_case(cases.load_cases(), case_id)
    if case is None:
        abort(404)
    view = cases.case_view(case, date.today())
    view["score"] = scoring.score_for(case)  # the served score
    view["explanation"] = explain.top_pushes(case_id) if SHOW_EXPLANATION else []
    return render_template("case.html", case=view)
