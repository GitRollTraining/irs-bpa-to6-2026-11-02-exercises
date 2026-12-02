"""A response the course saved for exercise 2's optional part: status code 200, and the score under
another name, "outputs", in place of "predictions". It stands for a small change to a response field.
The course made it up; no endpoint sent it. You do not need to read this code.
"""
import json


class SavedResponse:
    """A saved response: its status code and its body, read as a call's response is read."""

    def __init__(self, status_code: int, body: dict) -> None:
        """Keep the status code and the body."""
        self.status_code = status_code
        self._body = body
        self.text = json.dumps(body)

    def json(self) -> dict:
        """Return the body, decoded from JSON."""
        return json.loads(self.text)


def score_renamed() -> SavedResponse:
    """Return the saved response: status code 200, with the score under "outputs"."""
    return SavedResponse(200, {"outputs": ["no"]})
