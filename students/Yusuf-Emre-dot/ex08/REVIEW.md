# Review of the AI's weather service

Write in English or German. Keep each answer short; point to files and line numbers
(`weather_service/app.py:67`).

## 1. Which input gives a wrong answer or an error?

get Year hat ein Problem wenn SDK keinen Wert hat / 0 ist

## 2. Where is the same thing done twice?

Es wird zu oft if notna() abgefragt und ausgeschrieben bei einer änderung würde es sehr lange dauern um alle ifs
zu ändern da hilft eine Funktion.

## 3. What did it assume that the task doesn't say?

-999 wird als nan behandelt
Es hat die entscheidung getroffen nans meisten als 0 zu betrachten,statt nachzufragen, wie man das weitere behandeln sollte.

## 4. Which of its own tests (`tests/test_app.py`) could never fail, or test too little?

test_compare_years_valid():
fragt nie die differenz ab und es werden keine nan tests durchgeführt

Übergeordnet betrachtet, werden nur die keys und die status codes überprüft
es sollten konkrete berechnete ergebnisse überprüft werden

## 5. A question for the author

Warum wird nan gleich behandelt wie jeder andere Wert (Außer im return)?
Sollten unvollständige Jahre ein fehler werfen?

## 6. Would you merge it?

Wenn dieser Code wichtig ist als Projekt, dann würde ich es nicht Mergen.Der Code hat viele Edge case Fehler mit Nan.
Außerdem ist es durch viele If notna auch schwerer zum fixen wenn man die bedingung ändern will.
Die change requests wären: Hilfsfunktion für die Ifs und bei jeder Funktion exception Handling mit teilweise oder vollstandigen nans in einer Series, richtige tests die Werte abfragen

Es ist leichter den Code neu zu schreiben/korrigieren als alle changes zu ändern per hand
