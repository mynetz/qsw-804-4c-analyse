# Offene Fragen

**Kurz gesagt:** Was noch zu klären ist. Oben steht, was für das Hauptziel zählt.

## Hauptziel

- Gibt der Switch getaggte Frames ab Werk unverändert weiter?
- Wie behandelt er Frames mit Tag 1? Siehe [Trunk-Betrieb](trunk-betrieb.md).
- Werden BPDUs durchgelassen? Siehe [Trunk-Betrieb](trunk-betrieb.md).
- Wo steckt die PVID in den Port-Eigenschaften? Siehe [VLAN-Register](vlan.md#port-eigenschaften).
- Welcher Wert bedeutet „getaggt“ in der Tagging-Tabelle? Siehe [VLAN-Register](vlan.md).

## Hardware

- Hat der Switch-Chip weitere nutzbare Prozessorkerne? Siehe [98DX8312](chips/98dx8312.md#prozessoren).
- Wofür steht die letzte Null in `0xc81c0`? Siehe [98DX8312](chips/98dx8312.md#geräte-id).
- Ist der PHY sicher die P-Variante mit MACsec und PTP? Siehe [88X3340](chips/88x3340p.md).
- Welcher Mikrocontroller ist verbaut und was tut er? Siehe [Mikrocontroller](chips/mcu.md).
- Wie kommen die LED-Daten zum CPLD? Siehe [LCMXO2](chips/lcmxo2.md).
- Was befindet sich auf der Unterseite der Platine? Siehe [Platine](platine.md).
- Wie ist die Rollenverteilung am Steckplatz `LAN_BOARD`? Siehe [LAN_BOARD](pcie-lan-board.md).
- Welche Buchse gehört zu welchem Port? Siehe [Ports](ports.md).

## Firmware und Konsole

- Was steht in `mapping`, `pizza` und den beiden `device`-Dateien? Siehe [Firmware](firmware.md).
- Ist der ganze Flash per `md` lesbar? Siehe [Firmware](firmware.md).
- Funktioniert `wrd` interaktiv, und löscht das Lesen die MIB-Zähler? Siehe [Konsole](konsole.md).

[Zurück zur Übersicht](../README.md)
