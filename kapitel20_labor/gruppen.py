#!/usr/bin/env python3
"""Kapitel 20: ein eigenes virtuelles Haus je Praktikumsgruppe erzeugen.

Jede Gruppe bekommt ein Gateway (gruppe1, gruppe2, ...) mit denselben Geräten und Items
mit eigenem Präfix (G1_, G2_, ...). Der Startwert (seed) ist je Gruppe verschieden,
damit nicht alle Gruppen dieselben Messwerte sehen.

Aufruf:  python3 gruppen.py <anzahl> [ziel-conf-ordner]
"""
import pathlib
import sys

GERAETE = [  # (Thing-Typ, Thing-ID, Label, Parameter, [(Channel, Itemtyp, Itemname, Label)])
    ("light", "licht", "Deckenlicht", "maxLoad=12",
     [("power", "Switch", "Licht", "Licht"), ("brightness", "Dimmer", "Helligkeit", "Helligkeit [%d %%]")]),
    ("thermostat", "heizung", "Thermostat", "setpoint=21",
     [("setpoint", "Number:Temperature", "Soll", "Soll [%.1f °C]"),
      ("temperature", "Number:Temperature", "Ist", "Ist [%.1f °C]")]),
    ("contact", "fenster", "Fenster", "",
     [("state", "Contact", "Fenster", "Fenster [%s]"), ("control", "Switch", "Fenster_Test", "Fenster öffnen")]),
    ("motion", "bewegung", "Bewegungsmelder", "holdTime=60",
     [("motion", "Switch", "Bewegung", "Bewegung"), ("control", "Switch", "Bewegung_Test", "Bewegung auslösen")]),
    ("sensor", "klima", "Raumklima", "",
     [("co2", "Number:Dimensionless", "CO2", "CO₂ [%d ppm]")]),
]


def gruppe(n):
    gw = f"gruppe{n}"
    things = [f'Bridge virtualdevice:gateway:{gw} "Praktikum Gruppe {n}" [ updateInterval=10, seed={100 + n} ] {{']
    items = [f'Group G{n} "Gruppe {n}"']
    for typ, tid, label, par, channels in GERAETE:
        things.append(f'    Thing {typ} {tid} "{label} Gruppe {n}"' + (f" [ {par} ]" if par else ""))
        for ch, itype, name, ilabel in channels:
            einheit = 'unit="ppm", ' if ch == "co2" else ""
            items.append(f'{itype:<22} G{n}_{name:<14} "{ilabel}" (G{n}) '
                         f'{{ {einheit}channel="virtualdevice:{typ}:{gw}:{tid}:{ch}" }}')
    things.append("}")
    return "\n".join(things) + "\n", "\n".join(items) + "\n"


def main():
    anzahl = int(sys.argv[1])
    ziel = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else "openhab-conf")
    (ziel / "things").mkdir(parents=True, exist_ok=True)
    (ziel / "items").mkdir(parents=True, exist_ok=True)
    for n in range(1, anzahl + 1):
        things, items = gruppe(n)
        (ziel / "things" / f"gruppe{n}.things").write_text(things, encoding="utf-8")
        (ziel / "items" / f"gruppe{n}.items").write_text(items, encoding="utf-8")
    print(f"{anzahl} Gruppen angelegt in {ziel}")


if __name__ == "__main__":
    main()
