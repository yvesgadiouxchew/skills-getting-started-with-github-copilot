import pytest
from fastapi import HTTPException

from src.app import signup_for_activity, remove_participant


def test_signup_nonexistent_activity_raises():
    with pytest.raises(HTTPException) as exc:
        signup_for_activity("No Such Activity", "a@b.com")
    assert exc.value.status_code == 404


def test_remove_nonexistent_participant_raises():
    with pytest.raises(HTTPException) as exc:
        remove_participant("Chess Club", "notfound@example.com")
    assert exc.value.status_code == 404
