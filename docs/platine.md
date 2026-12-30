# Platine

**Kurz gesagt:** Auf der Oberseite gibt es unbestückte Plätze für einen zweiten Kupfer-PHY und einen Steckplatz. Das deutet auf ein gemeinsames Layout mit größeren Modellen hin. Die Unterseite wurde noch nicht angesehen.

Alle Beobachtungen stammen aus der Sichtprüfung der Oberseite (laut früherer Analyse).

| Beobachtung (bestätigt) | Deutung (vermutet) |
|---|---|
| Leerer Platz für einen zweiten PHY | gemeinsames Layout mit einem Modell mit 8 Combo-Ports (QSW-1208-8C oder QSW-M1208-8C); passt zu den Adressen 8–11 in `port_config` |
| Unbestückter Steckplatz `LAN_BOARD` | siehe [LAN_BOARD](pcie-lan-board.md) |
| Anschluss `Aldrin Console` | serielle Konsole des Switch-Chips, wohl die bereits genutzte |
| Anschlüsse `MCU_DEBUG_CONSOLE`, `MCU_ISP` | siehe [Mikrocontroller](chips/mcu.md) |
| `LCMXO2-1200UHC` bei den LEDs | siehe [LCMXO2](chips/lcmxo2.md) |
| Anschluss `SPI_FW_PRGM` | Programmieranschluss des Firmware-Flash, möglicher Weg für Sicherung und Wiederherstellung |

Dass die M-Reihe dieselbe Platine nutzt, ist plausibel, aber nicht belegt. Fehlende Plätze für CPU, DDR3 und NAND sprächen nicht dagegen, falls die CPU auf einer Steckkarte sitzt.

Siehe auch: [Hardware-Übersicht](hardware.md)

[Zurück zur Übersicht](../README.md)
