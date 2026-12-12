"""Kapitel 19: gemeinsame Fixtures – Verbindung zu openHAB aus Umgebungsvariablen."""
import os
import time

import pytest
from openhab import Items, OpenHABClient
from openhab_test_suite import ItemTester, ThingTester


@pytest.fixture(scope="session")
def client():
    return OpenHABClient(url=os.environ.get("OPENHAB_URL", "http://127.0.0.1:8080"),
                         token=os.environ["OPENHAB_TOKEN"])


@pytest.fixture(scope="session")
def befehl(client):
    """befehl("Item", "ON") sendet einen Befehl über die REST API."""
    api = Items(client)
    return lambda item, kommando: api.sendCommand(item, kommando)


@pytest.fixture(scope="session")
def items(client):
    return ItemTester(client)


@pytest.fixture(scope="session")
def things(client):
    return ThingTester(client)


def warte_auf(pruefung, sekunden=10.0, schritt=0.5):
    """Wiederholt pruefung(), bis sie True liefert oder die Zeit abläuft."""
    ende = time.time() + sekunden
    while time.time() < ende:
        if pruefung():
            return True
        time.sleep(schritt)
    return pruefung()
