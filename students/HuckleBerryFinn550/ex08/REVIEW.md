# Review of the AI's weather service

Write in English or German. Keep each answer short; point to files and line numbers
(`weather_service/app.py:67`).

## 1. Which input gives a wrong answer or an error?

`GET /year/<year with missing RSK days>`: 
--> sum skips nan values, if all rsk values are nan the result would be 0.0 instead of none
def test_nanValue_sum(monkeypatch):

## 2. Where is the same thing done twice?
in line 74,75,79, 43-52: it's asking if pd.notna() else none 
--> a helper function could be used:
    def naValueCheck(value):
        return value if pd.notna(value) else None 

## 3. What did it assume that the task doesn't say?

It assumes that missing rsk days are 0.0 instead of none (line: 66)
The statistic rounds to 2 decimals for some mean_temperature and total_precipitation

## 4. Which of its own tests (`tests/test_app.py`) could never fail, or test too little?
    def test_get_day_valid():
    only cehcks if day is existing but doesn't check if data is correct 

## 5. A question for the author

Why would you handle missing data as 0.0 values instead of none values? 

## 6. Would you merge it?

After the changes of missing data being handled as missing data. Right now it distorts data. 
