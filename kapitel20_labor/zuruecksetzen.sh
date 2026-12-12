#!/bin/bash
# Kapitel 20: nach dem Praktikum alle Gruppenhäuser entfernen
# Aufruf: ./zuruecksetzen.sh /etc/openhab
CONF=${1:-/etc/openhab}
rm -v "$CONF"/things/gruppe*.things "$CONF"/items/gruppe*.items "$CONF"/rules/gruppe*.rules 2>/dev/null
echo "Gruppenhäuser entfernt. Things und Items verschwinden, sobald openHAB die Dateien neu einliest."
