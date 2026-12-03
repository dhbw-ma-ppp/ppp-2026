"""Youapp_module=None AI's weather service. The AI's own tests are in test_app.py.

Two kinds of tests belong here:

1. A test that checks a *value*, not just that a key exists. It passes if the code is right.
2. A test that shows a problem: it fails on the AI's code. Mark it with
   @pytest.mark.xfail(strict=True, reason="..."), so CI stays green and everyone can see what is
   broken. If you fix the code, the test passes, strict=True makes pytest complain about that,
   and you remove the marker.
"""

import pandas as pd
import pytest
from fastapi.testclient import TestClient
from weather_service.app import app
import weather_service.app as app_module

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
    strict=True, reason="input years are not validated and there's no error handling"
)
def test_nanValue_sum(monkeypatch):
    fake_data = pd.DataFrame(
        {
            "date": pd.to_datetime(["2020-01-01", "2020-01-02", "2020-01-03"]),
            "year": [2020, 2020, 2020],
            "TMK": [10.0, 11.0, 12.0],
            "TXK": [15.0, 16.0, 17.0],
            "TNK": [5.0, 6.0, 7.0],
            "RSK": [None, None, None],  
            "SDK": [1.0, 2.0, 3.0],
        }
    )
    # monkeypatch replaces original data with fake_data
    # after test usual data is used again
    monkeypatch.setattr(app_module, "df", fake_data)
    data = client.get("/year/2020").json()
    assert data["total_precipitation"] is None
