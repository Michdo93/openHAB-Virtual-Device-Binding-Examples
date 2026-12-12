#!/usr/bin/env python3
"""Kapitel 21: Drehbuch für eine Vorführung im virtuellen Musterhaus.

Jede Szene schickt Befehle an openHAB, wartet kurz und zeigt, was das Haus daraus macht.
Mit --schnell laufen die Pausen kürzer (für die Probe).

Aufruf:  OPENHAB_TOKEN=... python3 drehbuch.py [--schnell]
"""
import os
import sys
import time

from openhab import Items, OpenHABClient, Things

client = OpenHABClient(url=os.environ.get("OPENHAB_URL", "http://127.0.0.1:8080"),
                       token=os.environ["OPENHAB_TOKEN"])
items, things = Items(client), Things(client)
PAUSE = 2 if "--schnell" in sys.argv else 8


def zeige(*namen):
    for n in namen:
        print(f"      {n:<42} {items.getItemState(n)}")


def szene(titel, befehle=(), danach=()):
    print(f"\n>>> {titel}")
    for item, wert in befehle:
        items.sendCommand(item, wert)
        print(f"      Befehl {item} = {wert}")
    time.sleep(PAUSE)
    zeige(*danach)


def status(uid):
    return things.getThing(uid).get("statusInfo", {}).get("status")


szene("1  Guten Morgen: Licht und Rollläden",
      [("muster_Wohnzimmer_Licht_Brightness", "70"), ("muster_Wohnzimmer_Rollladen_Position", "UP")],
      ["muster_Wohnzimmer_Licht_Power", "muster_Wohnzimmer_Licht_Brightness", "muster_Wohnzimmer_Rollladen_Position"])
szene("2  Es wird warm gemacht",
      [("muster_Wohnzimmer_Thermostat_Setpoint", "22.5")],
      ["muster_Wohnzimmer_Thermostat_Setpoint", "muster_Wohnzimmer_Thermostat_Temperature",
       "muster_Wohnzimmer_Thermostat_Valve"])
szene("3  Jemand kommt nach Hause",
      [("Demo_Haustuer_Auf", "ON"), ("Demo_Bewegung", "ON")],
      ["muster_Flur_Haustuer_State", "muster_Flur_Bewegung_Motion"])
szene("4  Störung: der Klimasensor fällt aus", [("Demo_Klima_Defekt", "ON")])
print(f"      Thing virtualdevice:sensor:muster:wohnzimmer_sensor ist {status('virtualdevice:sensor:muster:wohnzimmer_sensor')}")
szene("5  Der Techniker behebt die Störung", [("Demo_Klima_Defekt", "OFF")])
print(f"      Thing virtualdevice:sensor:muster:wohnzimmer_sensor ist {status('virtualdevice:sensor:muster:wohnzimmer_sensor')}")
szene("6  Aufräumen für die nächste Vorführung",
      [("Demo_Haustuer_Auf", "OFF"), ("muster_Wohnzimmer_Licht_Power", "OFF"),
       ("muster_Wohnzimmer_Thermostat_Setpoint", "21")],
      ["muster_Flur_Haustuer_State", "muster_Wohnzimmer_Licht_Power"])
print("\nVorführung beendet.")
