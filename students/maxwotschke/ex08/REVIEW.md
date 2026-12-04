# Review of the AI's weather service

Write in English or German. Keep each answer short; point to files and line numbers
(`weather_service/app.py:67`).

## 1. Which input gives a wrong answer or an error?

For each problem: the request, what comes back, what should come back, and the name of your
test in `tests/test_review.py`.

- request: GET /day/1975-01-8 (app.py line 35)
- what is returned: 200 with data
- should be returned: 400, because its the wrong format
- test: `test_wrong_date_format`

- request: GET /year/test (app.py line 57)
- what is returned: 422
- should be returned: 400, because /day returns 400 for invalid input, so this should do it too
- test: `test_year_with_invalid_input`

- request: GET /year/1787 (app.py line 70)
- what is returned: 500, ValueError
- should be returned: 200 with sunniest day `null`, because the README says missing values are handled as null
- test: `test_year_no_sunshine_values`

## 2. Where is the same thing done twice?
- calc_stats (app.py line 97) and get_year (app.py line 57) both calculate the same values:
  mean temperature (e.g. lines 65 and 97), total precipitation, hot days and the sunniest day

- in get_year(app.py line 57) and compare_years (app.py line 85) the year gets checked for data (lines 61, 90 and 92)

- return a if pd.notna(row["a"]) else None is used very often (lines 48-52, 74, 75, 79, 103, 104, 108, 155, 159, 163)

## 3. What did it assume that the task doesn't say?

The task is the prompt in the exercise README. What did the code decide on its own, and would
you have decided the same?

- -999 is turned into NaN (app.py line 14), I wouldve done that too
- values are rounded to 2 decimals (app.py lines 74, 75), I wouldve done that too,
  because it is better than cutting them off or returning the whole value

## 4. Which of its own tests (`tests/test_app.py`) could never fail, or test too little?

- test_hot_days_count (test_app.py line 132) can never fail,
  because the count is checked with >= 0 (test_app.py line 137) so its always true
  and its casted as an int, so isinstance( ,int) (test_app.py line 138) is also true

- test_get_day_invalid_format (test_app.py line 30) tests too little, 
  it does not test the missing 0, that i used in my own added test, for example

## 5. A question for the author

in /compare, differences.mean_temperature (app.py line 133) is the difference between the two yearly means, 
not a mean. Was this name chosen on purpose? 
A name like `mean_temperature_diff` would make it clear that the value is a difference, not a mean.

## 6. Would you merge it?

overall the code is working, but I would not merge it like that.
I would change the code in a way that my added tests dont break it anymore,
use helper functions instead of redundant code,
and rename mean_temperature so it fits better. 


