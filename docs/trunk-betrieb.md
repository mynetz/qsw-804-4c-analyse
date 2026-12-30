# Betrieb als Trunk-Switch

**Kurz gesagt:** Der Switch soll getaggte Frames unverändert durchreichen, ungetaggte sollen zu einem festen VLAN gehören. Ob das ab Werk klappt, ist noch **nicht gemessen**. Bis dahin sollte er nicht zwischen VLAN-Geräten eingesetzt werden.

## Entscheidungsweg

| Messergebnis | Bedeutung | Weg |
|---|---|---|
| `UNVERAENDERT` | Fall 1: Trunk funktioniert ohne Konfiguration | so nutzen, Regeln unten |
| `VERWORFEN` | Fall 2: Switch kennt das VLAN nicht | 2a oder 2b |
| `TAG ENTFERNT` | Fall 3: Netze würden vermischt | nicht einsetzen, 2a oder 2b |

- **2a, VLANs anlegen:** je VLAN Einträge wie bei VLAN 1, Ausgabe getaggt. Nach heutigem Stand 44 Registerwerte je VLAN. Offen ist der Wert für „getaggt“.
- **2b, Tag-Erkennung abschalten:** Der Switch behandelt alles als ungetaggt. Vermutlich wenige Register, aber gemeinsames MAC-Lernen für alle VLANs. Nur eine Idee, das Register ist unbekannt.

Beides erfordert Schreibzugriffe, die nur nach Zustimmung erfolgen, und müsste vermutlich nach jedem Start wiederholt werden.

## Regeln für Fall 1

- Das native VLAN legen die verwalteten Nachbargeräte fest. Es muss an allen Trunk-Ports gleich sein und darf nirgends zusätzlich getaggt gesendet werden.
- Tag 1 bis zum Test nicht verwenden: Intern nutzt der Switch vermutlich VLAN 1, getaggte und ungetaggte Frames könnten sich vermischen.

## Abnahmetests

Alle offen:

1. Tags 2, 100, 4094 und alle genutzten VLANs, beide Richtungen
2. Ungetaggter Verkehr parallel dazu
3. Keine Vermischung zwischen VLANs und ungetaggt
4. Verhalten bei Tag 1
5. Große Frames mit Tag, falls genutzt
6. Kupfer–Kupfer, Kupfer–SFP+, SFP+–SFP+
7. Verhalten direkt nach dem Einschalten
8. BPDUs der Nachbargeräte

Werkzeug: `werkzeuge/qsw_vlan_test.py`. Es deckt die Punkte 1 bis 6 und teilweise 8 ab und wurde bisher nur an virtuellen Interfaces geprüft (laut früherer Analyse).

Siehe auch: [VLAN-Register](vlan.md), [Ports](ports.md)

[Zurück zur Übersicht](../README.md)
