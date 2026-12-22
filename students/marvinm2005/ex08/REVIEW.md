# Review of the AI's weather service

Write in English or German. Keep each answer short; point to files and line numbers
(`weather_service/app.py:67`).

## 1. Which input gives a wrong answer or an error?

### Problem 1

**Request:** `GET /year/1783`  
**Response:** `Internal Server Error`  
**Expected:** A summary of the year (because it exists)  
**Test:** `test_year_no_sunshine_data()`

### Problem 2

**Request:** `GET /year/1787`  
**Response:** `Internal Server Error` (without it, preciprication would be reported as `0`)  
**Expected:** Preciprication should be NaN, or a message like "data missing" should be displayed  
**Test:** `test_year_without_precipitation()`

### Problem 3

**Request:** `GET /year/1781`  
**Response:** `Internal Server Error` (without it, number of hot days would be reported as `0`)  
**Expected:** `hot_days` should be NaN, or a message like "data missing" should be displayed  
**Test:** `test_year_without_max_temperature()`

## 2. Where is the same thing done twice?

The calculations in `/year` and `/compare` are nearly identical.
In both cases, the average temperature, total precipitation, the number of hot days, and the sunniest day are calculated. You could write a separate function.

## 3. What did it assume that the task doesn't say?

Missing precipitation measurements and hours of sunshine are interpreted as `0`.

## 4. Which of its own tests (`tests/test_app.py`) could never fail, or test too little?

1. `test_get_year_valid()`  
   Checks too little. Only the existence of certain fields are checked, not its content (line 50-53).

2. `test_hot_days_count()`  
   The test only checks if the number of hot days are equal or greater than `0` (line 137). It would still pass with an incorrect implementation.

## 5. A question for the author

Some years don't have a lot of data. Should a value for the sunniest day (for example) be returned even if it is not very meaningful?

## 6. Would you merge it?

Currently, no.

I wouldn't merge it because there are some real bugs in the program. For example, just a normal search for an existing year can lead to an Interal Server Error. Once the bugs have been fixed, merging would be acceptable, since the overall program structure is already good. But still, the code can be optimized in many ways — for example, by handling an incorrectly formatted input file (`mannheim.txt`) or removing duplicate calculations in the code.
