"""Your tests for the AI's weather service. The AI's own tests are in test_app.py.

Two kinds of tests belong here:

1. A test that checks a *value*, not just that a key exists. It passes if the code is right.
2. A test that shows a problem: it fails on the AI's code. Mark it with
   @pytest.mark.xfail(strict=True, reason="..."), so CI stays green and everyone can see what is
   broken. If you fix the code, the test passes, strict=True makes pytest complain about that,
   and you remove the marker.
"""

import pytest
from fastapi.testclient import TestClient
from weather_service.app import app

client = TestClient(app)


def test_day_values_match_the_file():
    # 2025-12-31 in mannheim.txt: TMK -2.1, TXK 2.4, TNK -7.6, RSK 0.0, SDK 0.1
    data = client.get("/day/2025-12-31").json()
    assert data["mean_temperature"] == -2.1
    assert data["max_temperature"] == 2.4
    assert data["min_temperature"] == -7.6
    assert data["precipitation"] == 0.0
    assert data["sunshine"] == 0.1


@pytest.mark.xfail(
    strict=True,
    reason="Years without sunshine data crash because idxmax() is called on all-NaN values.",
)
def test_year_without_sunshine_data():
    response = client.get("/year/1781")

    assert response.status_code == 200


@pytest.mark.xfail(
    strict=True,
    reason="Missing precipitation data is reported as 0 mm although the data is unavailable. (if problem 1 is fixed)",
)
def test_missing_precipitation_is_not_zero():
    response = client.get("/year/1787")

    assert response.status_code == 200
    assert response.json()["total_precipitation"] is None
