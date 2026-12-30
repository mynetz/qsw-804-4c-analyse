# Protokoll

**Kurz gesagt:** Chronologie der Schritte, neueste zuerst. Alle Einträge vom 30.12.2026 bis zur Messung sind Übernahmen oder Auswertungen vorhandener Daten, ohne neuen Zugriff auf den Switch.

## 30.12.2026: Auswertung vorhandener Dateien (neu)

- Port-Typen im Bootlog und PHY-Adressen 0–7 in zwei Dateien gefunden, siehe [Ports](ports.md).
- Kodierung der Framegröße abgeleitet, siehe [VLAN-Register](vlan.md#framegröße).
- Port-Eigenschaften werden von `fc_qos_config` mit gleichen Werten erneut geschrieben, siehe [VLAN-Register](vlan.md#port-eigenschaften).
- Abweichung bei der Geräte-ID: Log zeigt `0xc81c0`, siehe [98DX8312](chips/98dx8312.md#geräte-id).

## 30.12.2026: Übernahme des bisherigen Stands

- [Fähigkeiten](faehigkeiten.md) übernommen.
- [Trunk-Betrieb](trunk-betrieb.md) übernommen.
- [VLAN-Register](vlan.md) übernommen.
- [Ports](ports.md) übernommen.
- [Steckplatz LAN_BOARD](pcie-lan-board.md) übernommen.
- [Platine](platine.md) übernommen.
- [Hardware-Übersicht](hardware.md) übernommen.
- [LCMXO2](chips/lcmxo2.md) übernommen.
- [Mikrocontroller](chips/mcu.md) übernommen.
- [88X3340](chips/88x3340p.md) übernommen.
- [98DX8312](chips/98dx8312.md) übernommen.
- [Firmware](firmware.md) übernommen; Konfigurationsdateien erneut aus dem Log dekodiert, Ergebnis byteidentisch.
- [Konsole](konsole.md) übernommen.
- README, Glossar und Quellen angelegt.
- Rohdaten und Werkzeuge unverändert kopiert.
- Repository angelegt.

[Zurück zur Übersicht](../README.md)
