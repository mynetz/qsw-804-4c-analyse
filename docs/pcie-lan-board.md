# Steckplatz LAN_BOARD

**Kurz gesagt:** Der leere Steckplatz entspricht nach Bauform und Messungen dem Standard PCIe x1. Vermutlich war er für eine Steckkarte mit Management-Prozessor gedacht. Es darf vorerst nichts eingesteckt werden.

## Messungen am stromlosen Gerät (laut früherer Analyse)

| Befund | Status |
|---|---|
| 36 Kontakte, 4 Reihen zu 9 (A1–A18, B1–B18) | bestätigt |
| Masse an A4, A12, A18, B4, B16, B18 | bestätigt, passt zum Standard |
| B1, B2, A2, A3 verbunden (12-V-Gruppe) | bestätigt |
| A16, A17, B14, B15 nicht auf Masse (Daten) | bestätigt |
| Kondensatoren an B14/B15 bestückt | bestätigt (Sichtprüfung) |
| Standardbelegung PCIe x1 | abgeleitet |

Nicht gemeldet: Masse an A15, B7, B13. Offen: Verbindung der 12-V-Gruppe zur Versorgung, 3,3 V an B8, A9, A10, Leiterbahnen zum Switch-Chip, Widerstände am Takt A13/A14.

## Rollenverteilung (vermutet)

1. **Bevorzugt:** Die Steckkarte trägt die CPU und ist Host. Dazu passt die PCIe-x1-Verbindung im Bootlog des QSW-M1208-8C.
2. Der Switch-Chip ist Host, die Karte ein Netzwerkadapter. Dazu passt der Name, es setzt aber wohl interne CPU-Kerne voraus.

**Vorsicht:** Weder Karte noch Rechner anschließen, solange Spannungen und Rollen unklar sind.

Siehe auch: [98DX8312](chips/98dx8312.md#prozessoren), [Platine](platine.md)

[Zurück zur Übersicht](../README.md)
