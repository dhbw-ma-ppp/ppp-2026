"""Expected failures for two bugs found in the weather service review."""

import pytest
from fastapi.testclient import TestClient
from weather_service.app import app

client = TestClient(app, raise_server_exceptions=False)


@pytest.mark.xfail(strict=True, reason="strptime accepts a month and day without leading zeros")
def test_day_rejects_unpadded_date():
    response = client.get("/day/1790-1-1")
    assert response.status_code == 400


@pytest.mark.xfail(strict=True, reason="yearly summary fails with no sunshine measurements")
def test_year_without_sunshine_returns_available_measurements():
    response = client.get("/year/1781")
    assert response.status_code == 200
    data = response.json()
    assert data["mean_temperature"] == 11.85
    assert data["total_precipitation"] == 635.4
    assert data["sunniest_day"] is None
