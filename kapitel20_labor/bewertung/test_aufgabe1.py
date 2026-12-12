"""Kapitel 20: automatische Bewertung von Aufgabe 1 für alle Gruppen.

Aufruf:  OPENHAB_TOKEN=... GRUPPEN=3 pytest -q bewertung/
"""
import os
import time

import pytest
from openhab import Items, OpenHABClient

GRUPPEN = range(1, int(os.environ.get("GRUPPEN", "3")) + 1)
client = OpenHABClient(url=os.environ.get("OPENHAB_URL", "http://127.0.0.1:8080"),
                       token=os.environ["OPENHAB_TOKEN"])
items = Items(client)


def zustand(name):
    return items.getItemState(name)


def warte(name, wert, sekunden=20):
    ende = time.time() + sekunden
    while time.time() < ende:
        if zustand(name) == wert:
            return True
        time.sleep(0.5)
    return False


@pytest.mark.parametrize("n", GRUPPEN)
def test_fenster_senkt_sollwert(n):
    vorher = zustand(f"G{n}_Soll")
    items.sendCommand(f"G{n}_Fenster_Test", "ON")
    try:
        assert warte(f"G{n}_Soll", "12 °C"), f"Gruppe {n}: Sollwert nicht auf 12 °C"
    finally:
        items.sendCommand(f"G{n}_Fenster_Test", "OFF")
    assert warte(f"G{n}_Soll", vorher), f"Gruppe {n}: alter Sollwert {vorher} nicht wiederhergestellt"


@pytest.mark.parametrize("n", GRUPPEN)
def test_bewegung_schaltet_licht(n):
    items.sendCommand(f"G{n}_Bewegung_Test", "ON")
    assert warte(f"G{n}_Licht", "ON"), f"Gruppe {n}: Licht geht bei Bewegung nicht an"
