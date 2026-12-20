# Review of the AI's weather service

Write in English or German. Keep each answer short; point to files and line numbers
(`weather_service/app.py:67`).

## 1. Which input gives a wrong answer or an error?

#test_year_without_sunshine: 

Input: GET /year/1781
Output: Server Error

Was sollte zurückkommen:
Da das Jahr in Daten erfasst ist, sollte eine Zusammenfassung auch von diesem Jahr kommen

Ursache: 
Der Code ruft idxmax() auf der Spalte SDK auf, obwohl alle Sonnenstundenwerte fehlen.
#------------------------------------------------------------------------------------#

#test_missing_precipitation_is_not_zero()

Input: GET /year/1787
Output: Server Error

Was sollte zurückkommen:
Es sollte kein interner Serverfehler auftreten wie in Problem 1. Allerdings würde die Niederschlagsmenge als 0 angegeben werden, was jedoch auch nicht richtig wäre da wir ja keine Werte haben. Es sollte: ,,nicht verfügbar" z.B zurückgegeben werden 

Ursache:
pandas.Series.sum() gibt 0 zurück, obwohl alle Werte NaN sind


## 2. Where is the same thing done twice?

Die Jahresstatistiken werden zweimal berechnet, einmal in get_year() und einmal in calc_stats().

## 3. What did it assume that the task doesn't say?

#1---------------------------------------------------------------------#
Für die Aufgabe ist nicht angegeben ob gerundet werden soll oder nicht.
In diesem Fall macht es Sinn, würde man weiterrechnen oder weitere Analysen machen würde es an Genauigkeit verloren gehen.

Ich würde für diese Aufgabe jedoch auch runden da es hier sehr sinnvoll ist 

#2---------------------------------------------------------------------#
Der Code geht davon aus, dass für jedes Jahr Messwerte zum Sonnenschein vorhanden sind und somit immer ein sonnigster Tag ermittelt werden kann.

Nicht sinnvoll da die Aufgabenstellung nicht garantiert das es immer einen sonnigsten Tag gibt und der Datensatz enthält sogar Jahre ohne Messwerte zum Sonnenschein

## 4. Which of its own tests (`tests/test_app.py`) could never fail, or test too little?

Die Tests testen glaube ich nur ob Daten vorhanden sind und nicht ob die Berechnungen und Ergebnisse auch wirklich stimmen.

#-----------------------------------------------------------------------#

test_hot_days_count() testet zu wenig. Die Prüfbedingung (hot_days >= 0) kann praktisch nicht fehlschlagen, ausser Wert = -1 und das geht bei der aktuellen Implementierung nicht, da hot_days durch das Zählen der passenden Zeilen ermittelt wird und somit nicht negativ sein kann. Selbst ein völlig falsches Ergebnis von 0 würde den Test bestehen. Der Test überprüft also nicht, ob die Anzahl der heißen Tage tatsächlich korrekt berechnet wurde. Sinnvoller wäre es, das Ergebnis mit der tatsächlichen Anzahl der heißen Tage eines bestimmten Jahres aus dem Datensatz zu vergleichen.

## 5. A question for the author

Warum behandelst du hier NaN genauso wie 0?
Wie könnte man die Tests erweitern um auch zu prüfen ob die Berechnungen und Ergebnisse stimmen?


## 6. Would you merge it?

Zum Aktuellen Zeitpunkt würde ich ihn nicht mergen da es zu viele Unsicherheiten und Ungenauigkeiten gibt.
Sollte er die Fehler abändern wie z.B.: dass das Abrufen der Jahre ohne Messwerte einen Server Error ausgibt, kann man über einen nachträglichen Merge reden 
