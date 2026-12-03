# Review of the AI's weather service

Write in English or German. Keep each answer short; point to files and line numbers
(`weather_service/app.py:67`).

## 1. Which input gives a wrong answer or an error?

For each problem: the request, what comes back, what should come back, and the name of your
test in `tests/test_review.py`.

Request: GET /year/1781
- What is returned: HTTP 500. All sunshine measurements for 1781 are missing, idxmax() fails (weather_service/app.py:70)
- What should return: HTTP 200
- Test: test_year_without_sunshine_returns_200 checks the HTTP status code

Request: GET /day/2003-8-1
- What is returned: HTTP 200 with weather for August 1, 2003. strptime() accepts the single-digit (weather_service/app.py:35)
- What should return: HTTP 400, Task specifies YYYY-MM-DD, so valid path is /day/2003-08-01
- Test: test_day_rejects_non_padded_date checks that the request returns HTTP 400

## 2. Where is the same thing done twice?

get_year and the calc_status function inside compare_years both calculate the mean temperature, total
precipitation, numbers of hot day, and sunniest day. Both copies fail when a year has no sunshine measurements.
(weather_service/app.py:64–80 and :96–110)

## 3. What did it assume that the task doesn't say?

The task is the prompt in the exercise README. What did the code decide on its own, and would
you have decided the same?

- The code assumes that -999 means a measurement is missing (weather_service/app.py:14). It tells pandas to read -999 as NaN. 
I would make the same choice because otherwise a missing temperature could be counted as -999°C.

## 4. Which of its own tests (`tests/test_app.py`) could never fail, or test too little?

- test_hot_days_count only checks that the result for 2003 in a non-negative integer (tests/test_app.py:132–138). An implementation that always returned 0 would pass.

## 5. A question for the author

One genuine question about a design choice, as you'd ask it in a PR.

When two day have the same maximum sunshine duration, idxmax() selects the first one in the dataset (weather_service/app.py:70). Should the API return the earliest day in a tie, or shpuld it return every day that shares the maximum?
## 6. Would you merge it?

Overall, the code is working. But I would request changes before merging. 
- The day endpoint should enforce the specified date format.
- The year and comparison endpoints should return the available statistics when sunshine measurements are missing
I would merge when both regression tests pass.
