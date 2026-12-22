# Review of the AI's weather service

## 1. Which input gives a wrong answer or an error?

- `test_day_rejects_unpadded_date` covers `GET /day/1790-1-1`. It returns 200, but the
  date format requires two digits for the month and day, so I'd expect 400.
- `test_year_without_sunshine_returns_available_measurements` covers `GET /year/1781`.
  It returns 500 because there are no sunshine measurements. I'd expect 200 with the
  available temperature and rainfall and a `null` sunniest day. Comparing 1781 with
  2003 also returns 500 for the same reason.

## 2. Where is the same thing done twice?

In `app.py` (lines 64–81 and 95–110), both endpoints calculate and format the same
yearly stats. I'd put that in one function.

## 3. What did it assume that the task doesn't say?

The code assumes there's sunshine data every year. It also treats missing measurements
as zero for the rainfall total and hot-day count. I'd return `null` for both in a year
like 1787.

## 4. Which of its own tests (`tests/test_app.py`) could never fail, or test too little?

In `test_app.py` (line 132), the hot-day test would pass even if the count were always
zero. 

## 5. A question for the author

None
## 6. Would you merge it?

I'd ask for changes before merging. I'd fix date validation and how missing data is
handled, then add tests that check actual values from the file.
