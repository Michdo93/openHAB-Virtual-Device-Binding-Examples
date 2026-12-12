# openHAB Simulationen mit dem Virtual Device Binding – Beispiele zum Buch

Begleit-Repository zum Buch **„openHAB Simulationen mit dem Virtual Device Binding“** von Michael Christian Dörflinger.

Das Virtual Device Binding simuliert Licht, Steckdose, Thermostat, Rollladen, Kontakt, Bewegungsmelder, Raumsensor, Zähler und PV-Anlage – mit echten Things und Channels, ganz ohne Hardware. Wie das Binding selbst entsteht, zeigt der Band *openHAB & Binding-Entwicklung*; sein Code liegt in [openHAB-Binding-Entwicklung-Codes](https://github.com/Michdo93/openHAB-Binding-Entwicklung-Codes) (Ordner `kapitel17_fertig/`).

## Voraussetzungen

- openHAB 5 (lokal oder in Docker)
- das Virtual Device Binding als JAR im Ordner `addons/` – fertig zum Herunterladen unter [Releases von openHAB-Binding-Entwicklung-Codes](https://github.com/Michdo93/openHAB-Binding-Entwicklung-Codes/releases) (siehe Kapitel 2 im Buch)
- für die Kapitel 16, 19, 20 und 21: Python 3.10 oder neuer

## Benutzung

Jeder Kapitelordner enthält unter `openhab-conf/` Dateien für die Unterordner `things/`, `items/`, `rules/` und `sitemaps/` deiner openHAB-Konfiguration (z. B. `/etc/openhab` oder `conf/`). Kopiere sie dorthin – openHAB liest sie sofort ein.

```bash
cp -r kapitel05_licht/openhab-conf/* /etc/openhab/
```

Tipp: Lege Regeln erst einige Sekunden nach den Items ab, damit openHAB die Items beim Laden der Regeln schon kennt (Kapitel 5).

Die Python-Beispiele lesen Adresse und Token aus Umgebungsvariablen:

```bash
export OPENHAB_URL=http://127.0.0.1:8080
export OPENHAB_TOKEN=<dein-token>
pip install -r kapitel19_tests/requirements.txt
```

## Aufbau

| Kap. | Thema | Ordner | Dateien |
|---|---|---|---|
| 2 | Das Binding installieren | `kapitel02_installation/` | `openhab-conf/` (things) |
| 3 | Thing-Typen und Channels im Überblick | `kapitel03_katalog/` | `openhab-conf/` (things) |
| 4 | Items verknüpfen und bedienen | `kapitel04_bedienen/` | `openhab-conf/` (items, sitemaps, things) |
| 5 | Licht: Schalter, Dimmer und Farblicht | `kapitel05_licht/` | `openhab-conf/` (items, rules, things) |
| 6 | Steckdosen und Verbraucher | `kapitel06_verbraucher/` | `openhab-conf/` (items, rules, things) |
| 7 | Heizung und Thermostate | `kapitel07_heizung/` | `openhab-conf/` (items, rules, things) |
| 8 | Rollläden und Jalousien | `kapitel08_rolllaeden/` | `openhab-conf/` (items, rules, things) |
| 9 | Fenster, Türen und Bewegungsmelder | `kapitel09_kontakte/` | `openhab-conf/` (items, rules, things) |
| 10 | Raumklima: Temperatur, Feuchte und CO\textsubscript{2 | `kapitel10_raumklima/` | `openhab-conf/` (items, rules, things) |
| 11 | Energie: Zähler, PV-Anlage und Speicher | `kapitel11_energie/` | `openhab-conf/` (items, rules, things) |
| 12 | Zeitprofile und Zufall | `kapitel12_profile/` | `openhab-conf/` (items, things) |
| 13 | Einfache physikalische Modelle | `kapitel13_raummodell/` | `openhab-conf/` (items, things) |
| 14 | Ausfälle und Störungen | `kapitel14_stoerungen/` | `openhab-conf/` (items, rules, things) |
| 15 | Zeitraffer | `kapitel15_zeitraffer/` | `openhab-conf/` (items, rules, things) |
| 16 | Ein ganzes Haus | `kapitel16_haus/` | `haus.py`, `haus.yaml`, `openhab-conf/` (items, things) |
| 17 | Anwesenheit und Tagesablauf | `kapitel17_tagesablauf/` | `openhab-conf/` (items, rules, things) |
| 18 | Alarm und Energie | `kapitel18_alarm_energie/` | `openhab-conf/` (items, rules, things) |
| 19 | Regeln automatisch testen | `kapitel19_tests/` | `requirements.txt`, `tests/conftest.py`, `tests/test_regeln.py`, `openhab-conf/` (items, rules, things) |
| 20 | Labor und Praktikum | `kapitel20_labor/` | `aufgaben/aufgabe1.md`, `bewertung/test_aufgabe1.py`, `gruppen.py`, `musterloesung/gruppe1.rules`, `zuruecksetzen.sh`, `openhab-conf/` (items, things) |
| 21 | Vorführung beim Kunden | `kapitel21_vorfuehrung/` | `drehbuch.py`, `openhab-conf/` (items, things) |
| 22 | Von virtuell zu echt | `kapitel22_virtuell_zu_echt/` | `openhab-conf/` (items, things) |

## Lizenz

Die Beispiele stehen unter der [Eclipse Public License 2.0](LICENSE), wie openHAB selbst.

## Unterstützen

Wenn dir das Buch oder die Beispiele helfen, freue ich mich über einen Kaffee: [buymeacoffee.com/Michdo93](https://buymeacoffee.com/Michdo93)
