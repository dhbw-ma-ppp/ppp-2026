# Review of the AI's weather service

## 1. Which input gives a wrong answer or an error?

- `GET /year/1781` gibt einen Fehler 500. In diesem Jahr gibt es keine Sonnenwerte, und
  `idxmax()` stürzt dann ab (`app.py:70`). Richtig wäre 200 mit `sunniest_day: null`.
  Test: `test_year_without_sunshine_data`.
- `GET /year/1787` hätte 0.0 mm Regen, obwohl es gar keine Regenwerte gibt (`app.py:66`).
  Richtig wäre `null`. Test: `test_year_without_rain_data`.
- `GET /day/2020-1-5` wird angenommen, obwohl das Format YYYY-MM-DD sein soll (`app.py:35`).
  Richtig wäre 400. Test: `test_day_wrong_format_is_rejected`.

## 2. Where is the same thing done twice?

`get_year` (`app.py:59–81`) und `calc_stats` (`app.py:96–110`) rechnen genau dasselbe aus.
`get_year` sollte einfach `calc_stats` benutzen.

## 3. What did it assume that the task doesn't say?

Die Differenz ist immer Jahr 2 minus Jahr 1 (`app.py:119`). Jahre mit fehlenden Tagen werden
wie volle Jahre behandelt. Außerdem stehen im README erfundene Beispielwerte.

## 4. Which of its own tests (`tests/test_app.py`) could never fail, or test too little?

`test_hot_days_count` (`test_app.py:132–138`) prüft nur `hot_days >= 0`, das ist immer wahr.
Die anderen Tests prüfen nur, ob es einen Schlüssel gibt, aber nie den Wert.

## 5. A question for the author

Warum steht bei einem Jahr ohne Regenwerte 0.0 und nicht `null`?

## 6. Would you merge it?

Nein, erst nach Änderungen: Der Absturz bei Jahren ohne Sonnenwerte muss weg, fehlende Werte
sollen `null` sein, und die Tests sollen echte Werte prüfen.