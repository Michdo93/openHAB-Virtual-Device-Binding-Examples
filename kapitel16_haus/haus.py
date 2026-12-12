#!/usr/bin/env python3
"""Kapitel 16: erzeugt aus haus.yaml die Things und Items eines ganzen virtuellen Hauses
mit semantischem Modell (Etagen, Räume, Equipment, Points).

Aufruf:  python3 haus.py haus.yaml [ziel-conf-ordner]
"""
import sys
import pathlib
import yaml

# Gerätekürzel aus der Beschreibung -> (Thing-Typ, Equipment-Tag, Channels als (Channel, Itemtyp, Point, Property, Label))
GERAETE = {
    "licht":     ("light", "Lightbulb", [("power", "Switch", "Switch", "Light", "Licht"),
                                          ("brightness", "Dimmer", "Control", "Light", "Helligkeit")]),
    "thermostat": ("thermostat", "RadiatorControl", [("setpoint", "Number:Temperature", "Setpoint", "Temperature", "Soll"),
                                                     ("temperature", "Number:Temperature", "Measurement", "Temperature", "Ist"),
                                                     ("valve", "Dimmer", "Status", "Opening", "Ventil")]),
    "rollladen": ("shutter", "Blinds", [("position", "Rollershutter", "Control", "OpenLevel", "Rollladen")]),
    "sensor":    ("sensor", "Sensor", [("temperature", "Number:Temperature", "Measurement", "Temperature", "Temperatur"),
                                       ("humidity", "Number:Dimensionless", "Measurement", "Humidity", "Feuchte"),
                                       ("co2", "Number:Dimensionless", "Measurement", "CO2", "CO2")]),
    "fenster":   ("contact", "Window", [("state", "Contact", "OpenState", "Opening", "Fenster")]),
    "haustuer":  ("contact", "FrontDoor", [("state", "Contact", "OpenState", "Opening", "Haustür")]),
    "bewegung":  ("motion", "MotionDetector", [("motion", "Switch", "Status", "Presence", "Bewegung")]),
    "steckdose": ("plug", "PowerOutlet", [("power", "Switch", "Switch", "Power", "Steckdose"),
                                          ("load", "Number:Power", "Measurement", "Power", "Leistung")]),
}
NAMEN = {"licht": "Licht", "thermostat": "Thermostat", "rollladen": "Rollladen", "sensor": "Raumklima",
         "fenster": "Fenster", "haustuer": "Haustür", "bewegung": "Bewegung", "steckdose": "Steckdose"}
EINHEIT = {"humidity": ' { unit="%" }', "co2": ' { unit="ppm" }'}


def param(d):
    return ", ".join(f'{k}="{v}"' if isinstance(v, str) else f"{k}={v}" for k, v in d.items())


def erzeuge(beschreibung):
    h = beschreibung["haus"]
    hid, gw = h["id"], f'virtualdevice:gateway:{h["id"]}'
    things = [f'// erzeugt von haus.py aus der Beschreibung "{h["name"]}"',
              f'Bridge {gw} "{h["name"]}" [ {param(h.get("gateway", {}))} ] {{']
    items = [f'// erzeugt von haus.py – semantisches Modell für "{h["name"]}"',
             f'Group {hid} "{h["name"]}" ["Building"]']
    for etage in h["etagen"]:
        eid = f'{hid}_{etage["id"]}'
        items.append(f'Group {eid} "{etage.get("name", etage["id"])}" ({hid}) ["Floor"]')
        for raum in etage["raeume"]:
            rid = f'{hid}_{raum["id"]}'
            rname = raum.get("name", raum["id"])
            items.append(f'Group {rid} "{rname}" ({eid}) ["Room"]')
            for kuerzel in raum["geraete"]:
                typ, equip, channels = GERAETE[kuerzel]
                tid = f'{raum["id"].lower()}_{kuerzel}'
                things.append(f'    Thing {typ} {tid} "{NAMEN[kuerzel]} {rname}"')
                eq = f'{rid}_{kuerzel.capitalize()}'
                items.append(f'Group {eq} "{NAMEN[kuerzel]} {rname}" ({rid}) ["{equip}"]')
                for ch, itype, point, prop, label in channels:
                    meta = EINHEIT.get(ch, "")
                    link = f'channel="virtualdevice:{typ}:{hid}:{tid}:{ch}"'
                    if meta:
                        link = meta.strip()[2:-2] + ", " + link
                    items.append(f'{itype:<22} {eq}_{ch.capitalize():<12} "{label} {rname}" ({eq}) '
                                 f'["{point}", "{prop}"] {{ {link} }}')
    energie = h.get("energie", {})
    if energie:
        items.append(f'Group {hid}_Energie "Energie" ({hid}) ["Utility"]')
        if "zaehler" in energie:
            things.append(f'    Thing meter zaehler "Stromzähler" [ {param(energie["zaehler"])} ]')
            items.append(f'Number:Power {hid}_Hauslast "Hauslast" ({hid}_Energie) ["Measurement", "Power"] '
                         f'{{ channel="virtualdevice:meter:{hid}:zaehler:load" }}')
        if "pv" in energie:
            things.append(f'    Thing pv dach "PV-Anlage" [ {param(energie["pv"])} ]')
            items.append(f'Number:Power {hid}_PV "PV-Leistung" ({hid}_Energie) ["Measurement", "Power"] '
                         f'{{ channel="virtualdevice:pv:{hid}:dach:load" }}')
    things.append("}")
    return hid, "\n".join(things) + "\n", "\n".join(items) + "\n"


def main():
    quelle = pathlib.Path(sys.argv[1])
    ziel = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else "openhab-conf")
    hid, things, items = erzeuge(yaml.safe_load(quelle.read_text(encoding="utf-8")))
    (ziel / "things").mkdir(parents=True, exist_ok=True)
    (ziel / "items").mkdir(parents=True, exist_ok=True)
    (ziel / "things" / f"{hid}.things").write_text(things, encoding="utf-8")
    (ziel / "items" / f"{hid}.items").write_text(items, encoding="utf-8")
    print(f"{hid}: {things.count('Thing ')} Things, {items.count(chr(10)) - 1} Items und Gruppen geschrieben")


if __name__ == "__main__":
    main()
