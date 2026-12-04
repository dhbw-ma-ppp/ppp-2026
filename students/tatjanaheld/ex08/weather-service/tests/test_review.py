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
client_500 = TestClient(app, raise_server_exceptions=False)


def test_day_values_match_the_file():
    data = client.get("/day/2025-12-31").json()
    assert data["mean_temperature"] == -2.1
    assert data["max_temperature"] == 2.4
    assert data["min_temperature"] == -7.6
    assert data["precipitation"] == 0.0
    assert data["sunshine"] == 0.1


def test_year_2003_values():
    data = client.get("/year/2003").json()
    assert data["hot_days"] == 42
    assert data["total_precipitation"] == 420.6


def test_records_hottest_day():
    data = client.get("/records").json()
    assert data["hottest_day"] == {"date": "2015-08-07", "max_temperature": 39.8}


@pytest.mark.xfail(
    strict=True, reason="1781 hat keine SDK-Werte: idxmax() auf nur NaN stürzt ab (500)"
)
def test_year_without_sunshine_data():
    response = client_500.get("/year/1781")
    assert response.status_code == 200
    assert response.json()["sunniest_day"] is None


@pytest.mark.xfail(strict=True, reason="1787 hat keine RSK-Werte: sum() gibt 0.0 statt None")
def test_year_without_rain_data():
    response = client_500.get("/year/1787")
    assert response.status_code == 200
    assert response.json()["total_precipitation"] is None


@pytest.mark.xfail(
    strict=True, reason="Datum ohne führende Nullen wird angenommen und unverändert zurückgegeben"
)
def test_day_wrong_format_is_rejected():
    response = client.get("/day/2020-1-5")
    assert response.status_code == 400
