# Ports

**Kurz gesagt:** Die Firmware nutzt acht interne Ports, 4 bis 11. Vermutlich sind 4–7 die Combo-Ports und 8–11 die reinen SFP+-Ports. Welche Buchse zu welcher Nummer gehört, ist noch nicht geprüft.

| Port | Befund | Status und Beleg |
|---|---|---|
| 0–3 | nicht initialisiert | bestätigt: in `port_config` auskommentiert, Bootlog |
| 4–7 | Combo-Ports, PHY-Adressen 4–7 | abgeleitet, Buchsen nicht zugeordnet |
| 8–11 | reine SFP+-Ports | abgeleitet, Buchsen nicht zugeordnet |
| 5 | hatte bei der Aufzeichnung Link: SGMII, 1G, Vollduplex | bestätigt (Log) |

`port_config` spricht die PHY-Adressen 4–11 an, obwohl an Adresse 8 kein PHY antwortet. Vermutlich teilt sich die Firmware mit einem größeren Modell.

Siehe auch: [88X3340](chips/88x3340p.md), [Firmware](firmware.md)

[Zurück zur Übersicht](../README.md)
