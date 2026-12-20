# Review of the AI's weather service

Write in English or German. Keep each answer short; point to files and line numbers
(`weather_service/app.py:67`).

## 1. Which input gives a wrong answer or an error?

For each problem: the request, what comes back, what should come back, and the name of your
test in `tests/test_review.py`.

1: `get("year/1781")` ein Jahr ohne Sonnenscheindaten gibt einen Fehler aus, da .idmax() keinen Index bei fehlenden Werten zurückgibt. Eine Lösung wäre es einen Fehler auszugeben oder null zurückzugeben.

2: `get("day/2020-1-1")` gibt 200 zurück, obwohl eigentlich 400 zurückgegeben werden müsste, da ein anderes Datumsformat verwendet wird

## 2. Where is the same thing done twice?

In get_year (Zeile 57) und compare_years (Zeile 85) wird geprüft, ob für das angegebene Jahr Daten vorhanden sind (Zeilen 61, 90).

get_year in Zeile 57 und calc_stats in Zeile 97 berechnen den selben Wert.

## 3. What did it assume that the task doesn't say?

The task is the prompt in the exercise README. What did the code decide on its own, and would
you have decided the same?

Es hat vermutet, dass jedes Jahr einen sonnigsten Tag hat -> Fehler wenn es keinen gibt.

Die Werte in get_year werden auf zwei Nachkommastellen gerundet.

## 4. Which of its own tests (`tests/test_app.py`) could never fail, or test too little?

`test_hot_days_count()` (`tests/test_app.py:132`)

Hier wird nur getestet, ob hot_days >= 0 ist und überprüft keinen genauen Wert. Somit würde der Test fast immer erfüllt werden.

## 5. A question for the author

Wieso werden fehlende Daten zum Niederschlag als 0mm Regen interpretiert und nicht Null zurückgegeben. So können wir nicht unterscheiden, ob es keine Daten gibt oder es wirklich keine Regen gab.

## 6. Would you merge it?

Insgesamt funktioniert der Code, aber ich würde ihn so nicht mergen, da noch einige Probleme entstehen und für Missverständnisse sorgen können.
Wenn noch Änderungen vorgenommen werden, wodurch meine Tests nicht mehr fehlschlagen, dann wäre ein merge gerechtfertigt.
