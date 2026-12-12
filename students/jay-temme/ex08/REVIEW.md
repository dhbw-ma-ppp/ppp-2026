# Review of the AI's weather service

Write in English or German. Keep each answer short; point to files and line numbers
(`weather_service/app.py:67`).

## 1. Which input gives a wrong answer or an error?

For each problem: the request, what comes back, what should come back, and the name of your
test in `tests/test_review.py`.

request `GET /year/1781`, `GET /year/1782`, ..., `GET /year/1792`
returns `500 Error: Internal Server Error`
should return: `200` with body:
```
{
  "year": <1781, 1782, ..., 1792>,
  "mean_temperature": <data>,
  "total_precipitation": <data>,
  "hot_days": <data>,
  "sunniest_day": {
    "date": "<year>-<month>-<day>",
    "sunshine_hours": <data>
  }
}
```

## 2. Where is the same thing done twice?

`weather_service/app.py:87-110` does the same as `weather_service/app.py:59-81`.

## 3. What did it assume that the task doesn't say?

The task is the prompt in the exercise README. What did the code decide on its own, and would
you have decided the same?

It created the `root()` function (`weather_service/app.py:22-28`) which isn't mentioned in the prompt. This is a useful function as it helps users who don't know which endpoints exists. I'm not sure if I would've implemented something similar.

It rounds most floats to 2 decimal places. I would also have rounded, though probably to 3 decimal places.

For `GET /records` it only gives the date and data points in which the date has a record rather than all the available data for those days. I would've returned all data for those days.

## 4. Which of its own tests (`tests/test_app.py`) could never fail, or test too little?

`test_hot_days_count()` only asks that the tested year has at least 1 hot day, rather than a specific number of hot days for a year we know the number of hot days for.

## 5. A question for the author

One genuine question about a design choice, as you'd ask it in a PR.

Why not return the full data for the days from `GET /records`?

## 6. Would you merge it?

Yes, no, or "after these changes: ...". Why?

After these changes:
- The problem mentioned in [1.](./REVIEW.md#6) gets fixed
- `test_hot_days_count()` gets updated to test for a specific year with a known hot day count.
- The duplicate code mentioned in [2.](./REVIEW.md#27) gets turned into one.
- The warning given by `uv run pytest students/<login>/ex08` gets fixed.