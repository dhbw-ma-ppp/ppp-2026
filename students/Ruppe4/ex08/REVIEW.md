# Review of the AI's weather service

Write in English or German. Keep each answer short; point to files and line numbers
(`weather_service/app.py:67`).

## 1. Which input gives a wrong answer or an error?

test_year_without_sunshine: Fragt man das Jahr 1781 ab, stürzt das Programm ab, statt beim sonnigsten Tag „keine Daten“ zu zeigen.
test_compare_with_year_without_sunshine: Vergleicht man 1781 mit 2000, stürzt das Programm ebenfalls ab, statt fehlende Werte als null zu zeigen.
test_missing_precipitation_is_not_zero: Fehlen die Regenwerte eines Jahres, zeigt das Programm 0.0 mm Regen statt null.
test_missing_max_temperature_is_not_zero_hot_days: Fehlen die Höchsttemperaturen eines Jahres, zeigt das Programm 0 heiße Tage statt null.

## 2. Where is the same thing done twice?

Die Jahresstatistik steht in get_year und noch einmal in calc_stats.
x if pd.notna(x) else None wird vielfach wiederholt. Eine Hilfsfunktion reicht.
Hilfsfunktion:

def value_or_none(value):
"""Turn a missing value (NaN) into None, so it becomes null in JSON."""
return value if pd.notna(value) else None

## 3. What did it assume that the task doesn't say?

Fehlende Werte sind -999. Das ist die DWD-Konvention und sinnvoll, steht aber nicht in der Aufgabe.
Unvollständige Jahre werden wie vollständige behandelt => Das würde ich ändern damit man unterscheiden kann, ob in den Jahren wirklich werte stehen oder doch keine vorhanden sind.

## 4. Which of its own tests (`tests/test_app.py`) could never fail, or test too little?

test_hot_days_count: prüft nur hot_days >= 0 und den Typ. Eine Anzahl ist nie negativ. Der Test wäre auch bei falscher Schwelle (z. B. > 25) grün, obwohl der Name korrektes Zählen verspricht.
test_get_year_valid, test_compare_years_valid, test_get_records: prüfen fast nur, ob Schlüssel existieren. Falsche Summen, Differenzen oder Rekorde fallen nicht auf.
test_get_day_valid: date ist nur die zurückgegebene Eingabe, bei den Messwerten wird kein Wert geprüft.
test_root: prüft nur Schlüssel.
Kein Test deckt fehlende Werte ab. 1781-01-15 wird als Tag abgefragt, /year/1781 aber nie.

## 5. A question for the author

Wie soll sich /year bei einem unvollständigen Jahr verhalten?
Sollen die Werte aus den vorhandenen Tagen liefern, null liefern oder die Anzahl fehlender Tage mit angeben?

## 6. Would you merge it?

Ich würde nicht mergen,da:

1. Fehlende Daten als null behandelt weerden als als fehlend.
2. Hilfsfunktion für die Dopplung erstellen
3. Tests bauen die Konkrete Daten prüfen

Ich würde es erst nach diesen Verbesserungen Mergen, da dann die Daten besser ausgewertet werden.
