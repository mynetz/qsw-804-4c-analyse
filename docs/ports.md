# Ports

**Kurz gesagt:** Die Firmware nutzt acht interne Ports, 4 bis 11. Vermutlich sind 4–7 die Combo-Ports und 8–11 die reinen SFP+-Ports. Welche Buchse zu welcher Nummer gehört, ist noch nicht geprüft.

| Port | Befund | Status und Beleg |
|---|---|---|
| 0–3 | nicht initialisiert | bestätigt: in `port_config` auskommentiert, Bootlog |
| 4–7 | Combo-Ports, PHY-Adressen 4–7 | abgeleitet, Buchsen nicht zugeordnet |
| 8–11 | reine SFP+-Ports | abgeleitet, Buchsen nicht zugeordnet |
| 5 | hatte bei der Aufzeichnung Link: SGMII, 1G, Vollduplex | bestätigt (Log) |

`port_config` spricht die PHY-Adressen 4–11 an, obwohl an Adresse 8 kein PHY antwortet. Vermutlich teilt sich die Firmware mit einem größeren Modell.

## Weitere Belege aus den Dateien

- Der Bootlog meldet für Port 4–7 `type =3`, für Port 8–11 `type =1` (**bestätigt**). Das stützt die Aufteilung in zwei Portarten; die Bedeutung der Werte ist **vermutet**.
- `xfi_tx` stellt die Sendesignale der Ports 8–11 von Hand ein (**bestätigt**). Das passt zu direkt angebundenen SFP+-Ports.
- `eee_config` und `fc_qos_config` sprechen die PHY-Adressen **0–7** an, `port_config` und `led_config` dagegen 4–11 (**bestätigt**). Die frühere Analyse nennt nur 4–11. Die Dateien stammen also vermutlich aus verschiedenen Vorlagen.

Siehe auch: [88X3340](chips/88x3340p.md), [Firmware](firmware.md)

[Zurück zur Übersicht](../README.md)
