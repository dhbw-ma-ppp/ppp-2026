# Review of the AI's weather service

Write in English or German. Keep each answer short; point to files and line numbers
(`weather_service/app.py:67`).

## 1. Which input gives a wrong answer or an error?

#### Problem 1

**Request**

```
GET /year/1781
```

**What comes back**

The service returns an internal server error.

**What should come back**

A normal yearly summary because the year exists in the dataset.

**Test**

```
test_year_without_sunshine_data()
```

**Reason**

The code calls `idxmax()` on the `SDK` column although all sunshine values are missing.

---

#### Problem 2

**Request**

```
GET /year/1787
```

**What comes back**

Internal server error

**What should come back**

There shouldn't be an internal server error (problem 1). But the precipitation would be reported as 0 but it should be reported as e.g. unavailable because all `RSK` values are missing.

**Test**

```
test_missing_precipitation_is_not_zero()
```

**Reason**

`pandas.Series.sum()` returns `0` although all values are `NaN`.

## 2. Where is the same thing done twice?

The yearly statistics are calculated twice:

- `get_year()` (`weather_service/app.py:57`)
- `calc_stats()` inside `compare_years()` (`weather_service/app.py:96`)

Both functions calculate:

- mean temperature
- total precipitation
- hot days
- sunniest day

This logic should be extracted into a shared function.

## 3. What did it assume that the task doesn't say?

The code assumes that every year contains sunshine measurements and therefore always has a valid sunniest day.

The task does not guarantee this, and the dataset contains years without sunshine data.

## 4. Which of its own tests (`tests/test_app.py`) could never fail, or test too little?

`test_hot_days_count()` (`tests/test_app.py:132`) tests too little.

It only checks:

```
assert data["hot_days"] >= 0
assert isinstance(data["hot_days"], int)
```

The test does not verify whether the reported number of hot days is actually correct.

The test only checks whether the key exist in the JSON response and does not verify the returned values.

## 5. A question for the author

Why did you choose to treat missing precipitation data as `0 mm` instead of returning `null` or indicating that the value is unavailable?

## 6. Would you merge it?

**After these changes.**

The overall structure is good and the API mostly follows the specification, but it currently:

- fails for valid years with missing sunshine data
- can return misleading results for missing precipitation data

I would fix these issues before merging.
