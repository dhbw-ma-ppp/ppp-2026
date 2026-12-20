# Review of the AI's weather service

Write in English or German. Keep each answer short; point to files and line numbers
(`weather_service/app.py:67`).

## 1. Which input gives a wrong answer or an error?

Test 1:

Test-Name:
    test_invalid_year()

Input:
    client.get("/year/twothousand").status_code == 200
    client.get("/year/2000.0").status_code == 402

Returns:
    status_code == 402
    status_code == 200

Why:
    The test returns error 402 when no data is found for the year or the year is in the wrong format.
    However when you pass a float like 2000.0 the number is automatically converted to the valid year 2000


Test 2:

Test-Name:
    test_no_available_data()

Input:
    response = client.get("/year/1781")
    response.status_code == 200

Returns:
    ValueError

Why:
    The test returns a ValueError since there is no data for some of the sections in the year 1781


## 2. Where is the same thing done twice?

Tests like these are repeated when one or two would be enough to ensure data is available and contains said data:

assert "mean_temperature" in data
assert "max_temperature" in data
assert "min_temperature" in data
assert "precipitation" in data
assert "sunshine" in data

## 3. What did it assume that the task doesn't say?

It was not explicitly stated how wrong years are handled so returning 402 is fine.
The automatic conversion to an int from floats is beneficial.

## 4. Which of its own tests (`tests/test_app.py`) could never fail, or test too little?

Constantly checking if data contains things like "mean_temperature" or "precipitation" is to be expected but it would be
mor intersting to check if data has the correct values or format

## 5. A question for the author

Why does main.py simply contain a call to itself and a print statement?
Should a file without much purpose not be deleted or the code be moved elsewhere?

## 6. Would you merge it?

Maybe...
The program does work and has bare-bone error handling implemented.
