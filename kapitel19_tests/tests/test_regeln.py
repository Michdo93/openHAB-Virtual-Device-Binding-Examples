"""Kapitel 19: Regeln des Testhauses mit virtuellen Geräten prüfen."""
from conftest import warte_auf

GATEWAY = "virtualdevice:gateway:test"


def test_alle_geraete_online(things):
    for uid in [GATEWAY, "virtualdevice:motion:test:flur", "virtualdevice:light:test:flur",
                "virtualdevice:contact:test:fenster", "virtualdevice:thermostat:test:wohnzimmer"]:
        assert things.isThingOnline(uid), uid


def test_bewegung_schaltet_flurlicht(befehl, items):
    befehl("Flur_Ausloesen", "ON")          # Bewegung im Flur
    assert warte_auf(lambda: items.checkItemHasState("Flur_Licht", "ON"))
    # holdTime=5 s: danach ist keine Bewegung mehr und das Licht geht aus
    assert warte_auf(lambda: items.checkItemHasState("Flur_Licht", "OFF"), sekunden=15)


def test_offenes_fenster_schliesst_ventil(befehl, items):
    befehl("WZ_FensterTest", "ON")
    assert warte_auf(lambda: items.checkItemHasState("WZ_FensterAuf", "ON"))
    assert warte_auf(lambda: items.checkItemHasState("WZ_Ventil", "0"))
    befehl("WZ_FensterTest", "OFF")
    assert warte_auf(lambda: items.checkItemHasState("WZ_FensterAuf", "OFF"))


def test_ausfall_wird_gemeldet(befehl, items, things):
    befehl("Kuehlschrank_Defekt", "ON")
    assert warte_auf(lambda: things.isThingOffline("virtualdevice:plug:test:kuehlschrank"))
    assert warte_auf(lambda: items.checkItemHasState("Stoermeldung", "Kühlschrank OFFLINE"))
    befehl("Kuehlschrank_Defekt", "OFF")
    assert warte_auf(lambda: items.checkItemHasState("Stoermeldung", "keine"))
