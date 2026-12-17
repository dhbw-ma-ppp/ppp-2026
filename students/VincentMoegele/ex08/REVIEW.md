# Review of the AI's weather service

Write in English or German. Keep each answer short; point to files and line numbers
(`weather_service/app.py:67`).

# Code Review: weather_service

## 1. Welche Eingabe liefert ein falsches Ergebnis oder einen Fehler?

### Fehler 1: `GET /year/1938` → 500 Internal Server Error

- Für alle Jahre ohne Sonnenstunden-Werte (z. B. 1938) wird dieser Fehler zurückgegeben.
- Die Anfrage sollte trotzdem funktionieren, und fehlende Werte sollten entsprechend gekennzeichnet werden. Auch ohne Sonnenstunden-Aufzeichnungen erwarte ich, dass die übrigen Werte wie `mean_temperature` zurückgegeben werden.
- **Test:** `test_year_sunshine_NaN()`
- **Ursache:** `weather_service/app.py:70`

  ```python
  sunniest = year_data.loc[year_data["SDK"].idxmax()]
  ```

  Wenn alle Werte NaN sind, wirft `idxmax()` einen Fehler.

### Fehler 2: `GET /compare?year1=2020&year2=1938` → 500 Internal Server Error

- Es gilt dasselbe wie oben.
- **Test:** `test_compare_year_with_NaN`
- **Ursache:** `weather_service/app.py:100`

  ```python
  sunniest = data.loc[data["SDK"].idxmax()]
  ```

### Fehler 3: NaN wird bei Berechnungen als 0 verrechnet

- Bei Berechnungen wie `mean()` werden NaN-Werte als 0 behandelt und verfälschen das Ergebnis, z. B. in `weather_service/app.py:97`.

## 2. Wo wird dasselbe doppelt gemacht?

- In `get_year()` und `compare_years()` werden die gleichen Berechnungen durchgeführt (min/max-Temperatur, Niederschlag usw.).
- **Vorschlag:** `calc_stats()` verallgemeinern (so umschreiben, dass sie nur ein Jahr verarbeitet) und als eigene Funktion auslagern. Beide Funktionen können sie dann nutzen, was den Aufwand verringert und den Code für Erweiterungen flexibler macht.

## 3. Was hat die KI angenommen, das die Aufgabe nicht vorgibt?

### a) −999 wird als NaN gelesen

- Der Prompt sagt nicht, dass −999 als NaN behandelt werden soll.
- Ich würde genauso entscheiden. Mit −999 als Niederschlagswert eine Summe zu bilden, ergibt keinen Sinn, und in ex07 wurde ebenfalls so vorgegangen.

### b) Rundung auf 2 Nachkommastellen

- Die Rundung ist nicht vorgegeben. Für die Ausgabe ist sie sinnvoll, aber es geht Genauigkeit verloren, wenn man mit den Werten weiterrechnen will.
- Ich würde ebenfalls runden, in der Ausgabe aber explizit darauf hinweisen.

### c) NaN wird als 0 interpretiert

- Der falsche Umgang mit NaN führt zu fehlerhaften Ergebnissen. Beispiel: Der Durchschnitt von `[4, NaN, NaN, NaN]` ist laut Code 4/4 = 1, korrekt wäre 4.
- **Mein Vorschlag:**
  - NaN-Werte herausfiltern und nur mit den vorhandenen Werten rechnen.
  - In der Ausgabe kennzeichnen, dass Werte fehlen und das Ergebnis nur auf den vorhandenen Werten basiert.
  - Fehlen zu viele Werte, in der Ausgabe angeben, dass das Ergebnis wegen fehlender Daten nicht ermittelt werden kann.

### d) Hard-coded Pfad zur Datendatei

- `mannheim.txt` liegt außerhalb des Ordners `weather_service`. Das erschwert die Weitergabe, da der Code nur funktioniert, wenn auch der Überordner mit der Datei geteilt wird.
- Ich würde die Datei innerhalb des Ordners ablegen.

## 4. Welche Tests (`tests/test_app.py`) könnten nie fehlschlagen oder testen zu wenig?

### Allgemein

- Die Tests prüfen grundsätzlich nur, ob Daten vorhanden sind. Kein Test prüft, ob die Berechnungen richtig sind und die Ergebnisse stimmen.

### `test_hot_days_count()` kann nicht fehlschlagen

1. **Summe nie negativ:** In `app.py:67` wird `hot_days = (year_data["TXK"] >= 30).sum()` berechnet. Eine Summe von Booleans kann nicht negativ werden, daher schlägt `assert data["hot_days"] >= 0` (`test_app.py:137`) nie fehl.
2. **Typ-Prüfung ist unnötig:** In `app.py:76` wird `"hot_days": int(hot_days)` gecastet. Deshalb kann `assert isinstance(data["hot_days"], int)` (`test_app.py:138`) nie fehlschlagen, denn geprüft wird ein Wert, der vorher selbst zu `int` gemacht wurde.

## 5. Eine Frage an den Autor

- Warum testest du die Funktionen nicht auf richtige Berechnungen?
- Warum behandelst du NaN genauso wie 0?

## 6. Würdest du mergen?

**Nein, im derzeitigen Zustand würde ich den PR nicht mergen.** Für eine Freigabe müssten folgende Änderungen erfolgen:

1. **Fehlerbehandlung bei fehlenden Daten:** Jahre ohne Werte dürfen keinen 5xx-Fehler auslösen, der die gesamte Ausgabe überdeckt. Stattdessen sollten nur die nicht berechenbaren Werte als solche gekennzeichnet werden.
2. **NaN-Behandlung:** NaN darf nicht als 0 interpretiert werden (siehe oben).
3. **Doppelter Code:** Die Statistik-Berechnung (siehe Punkt 2) sollte ausgelagert werden. Das vereinfacht Erweiterungen und verbessert die Lesbarkeit.
4. **Hard-coded Pfad:** Die Datendatei sollte im Projektordner liegen (siehe Punkt 3), damit der Code leichter weitergegeben werden kann.
5. **Durchschnitt von `hot_days` und Differenzen in `compare`:** Diese sind nur korrekt, wenn alle Werte vorhanden sind, und müssen ebenfalls nachgebessert werden.
