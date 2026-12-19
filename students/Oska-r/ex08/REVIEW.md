# Review of the AI's weather service

Write in English or German. Keep each answer short; point to files and line numbers
(`weather_service/app.py:67`).

## 1. Which input gives a wrong answer or an error?

test_compare_with_missing_column():
Request: /compare?year1=1791&year2=2001
Returns: 500 Internal Server Error
What should return: normal compare return without the SDK

test_wrongly_formatted_string():
Request: /day/1781-1-1
Returns: Data for 1781-01-01
What should return: Bad Request 400

## 2. Where is the same thing done twice?

Calcualating mean_temp, total_precip, hot_days and sunniest and rounding them.

## 3. What did it assume that the task doesn't say?

That 1781-1-1 is the same as 1781-01-01 → I wouldnt have done

That -999 are na_values → I would have done the same

Assumed what errors to throw when → I would have done the same

In get_records he only returns one value in case of a tie → I would have returned a list

## 4. Which of its own tests (`tests/test_app.py`) could never fail, or test too little?

In hot_days_count hot_days is always bigger or equal to 0.

All the tests that just check wether a key like "hottest_day" is in data, don't do much, because it is always in the returned dict doesnt matter whats the value for it.

## 5. A question for the author

Why dont you check wether mannheim.txt gets read correctly or has the right format or is missing something?

## 6. Would you merge it?

I would merge it after the 2 errors mentionend in 1 are fixed and calculating and rounding mean_temp, ... is being refactored into its own function.
