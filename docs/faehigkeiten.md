# Fähigkeiten

**Kurz gesagt:** Die Chipfamilie kann deutlich mehr, als das Gerät anbietet. Die Angaben stammen aus Unterlagen zur Familie und zu Schwesterchips und sind **nicht am Gerät geprüft**.

## Switch-Chip 98DX8312

Sicherheit durchgehend: **vermutet** für dieses Modell.

| Funktion | Angabe | Quelle |
|---|---|---|
| VLAN | 802.1Q und 802.1ad, 4k aktive VLANs | MikroTik, Prestera allgemein |
| MAC-Tabelle | bis 32K; QNAP nennt für dieses Gerät 27K | MikroTik (98DX8332), QNAP |
| ACL-Regeln | 256 | MikroTik (98DX8332) |
| Maximale Framegröße | 10218 Bytes; QNAP stellt 9216 ein | MikroTik (98DX8332), `jumbo_9216` |
| LAG (bis 8 Ports), Mirroring, Port-Isolation, Storm Control | vorhanden | MikroTik, Prestera allgemein |
| L3 | IPv4-/IPv6-Router, LPM-Tabellen | Marvell, 98DX83xx |
| Tunnel | VXLAN-GPE, NVGRE, Geneve, SPB | Marvell, 98DX83xx |
| Zeitstempel | PTP nach IEEE 1588v1/v2 | Marvell, 98DX83xx |
| Geschwindigkeiten | 1G, 2,5G, 5G, 10G, 20G, 40G | Marvell, 98DX83xx, evtl. nicht jede Variante |

## Grenzen des Geräts

- Die Hilfe zeigt keine Befehle für VLAN, LAG oder Mirroring, nur rohe Registerzugriffe (**bestätigt**, Log; die Hilfe-Ausgabe ist lückenhaft).
- LACP oder RSTP bräuchten zusätzliche Software, für die der freie Heap praktisch nicht reicht (**abgeleitet**).

Quellen: [Quellen](quellen.md)

Siehe auch: [98DX8312](chips/98dx8312.md), [88X3340](chips/88x3340p.md), [VLAN-Register](vlan.md)

[Zurück zur Übersicht](../README.md)
