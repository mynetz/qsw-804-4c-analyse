# Logikbaustein Lattice LCMXO2-1200UHC

**Kurz gesagt:** Ein programmierbarer Baustein nahe den LEDs. Er steuert vermutlich die Port-Anzeigen.

- Typ `LCMXO2-1200UHC` (MachXO2) mit internem Konfigurationsspeicher: **bestätigt** (Aufdruck, laut früherer Analyse).
- Steuert die Port-LEDs: **vermutet** (Lage auf der Platine).
- Weg der LED-Daten vom Switch-Chip: offen. `led_config` beschreibt die LED-Einstellungen der PHYs (Register `0xf020`–`0xf023`) und Switch-Register ab `0x21000000`; letztere könnten eine LED-Schnittstelle sein (**vermutet**).

**Vorsicht:** JTAG nicht anschließen, den Baustein nicht löschen oder programmieren.

Siehe auch: [Platine](../platine.md), [Firmware](../firmware.md)

[Zurück zur Übersicht](../../README.md)
