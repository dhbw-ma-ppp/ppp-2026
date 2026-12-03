# Review of the AI's weather service

Write in English or German. Keep each answer short; point to files and line numbers
(`weather_service/app.py:67`).

## 1. Which input gives a wrong answer or an error?

For each problem: the request, what comes back, what should come back, and the name of your
test in `tests/test_review.py`.

The request GET /year/1781 returns a status code 400, it should instead return a 200 with empty data "test_year_without_sunshine_data"

datetime.strptime will accept dates without leading zeros unlike expected by the code
test_rejects_without_leading_zeros

## 2. Where is the same thing done twice?

Yearly stats are calculated twice, once in get_year() and in calc_stats()

## 3. What did it assume that the task doesn't say?

The task is the prompt in the exercise README. What did the code decide on its own, and would
you have decided the same?

Every year has at least 1 valid Sunshine value

## 4. Which of its own tests (`tests/test_app.py`) could never fail, or test too little?

def test_hot_days_count():
"""Test that hot days (max temp >= 30°C) are counted correctly."""
response = client.get("/year/2003") # Using a recent year that likely has hot days
assert response.status_code == 200
data = response.json()
assert data["hot_days"] >= 0
assert isinstance(data["hot_days"], int)

This can almost never fail, it doesn't check the precise number but only if there are non negative hot days

## 5. A question for the author

One genuine question about a design choice, as you'd ask it in a PR.

Why does compare_years have its own calc_stats, while get_year repeats the same code inline?

## 6. Would you merge it?

Yes, no, or "after these changes: ...". Why?

After the issues I mentioned are fixed and proper tests are used.
