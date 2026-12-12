# Aufgabe 1 – Lüften und Heizen

Schreibe für dein Gruppenhaus (Items mit Präfix `G<n>_`) eine Regel in
`conf/rules/gruppe<n>.rules`:

1. Ist das Fenster offen, wird der Sollwert des Thermostats auf 12 °C gesetzt.
2. Wird das Fenster wieder geschlossen, gilt wieder der vorherige Sollwert.
3. Löst der Bewegungsmelder aus, geht das Licht an; endet die Bewegung, geht es aus.

Teste deine Regel mit den Schaltern `G<n>_Fenster_Test` und `G<n>_Bewegung_Test`.
