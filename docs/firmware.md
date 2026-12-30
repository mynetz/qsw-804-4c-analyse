# Firmware

**Kurz gesagt:** Beim Einschalten lädt der Switch eine kleine Firmware aus dem Flash und arbeitet eine feste Liste von Einstellungsdateien ab. Der Flash enthält zwei Kopien der Firmware. Alle Einstellungen sind Werksvorgaben; eine Speicherfunktion für eigene Einstellungen ist nicht bekannt.

## Startablauf

**Bestätigt** durch den Bootlog in `rohdaten/qnap-console.log`:

1. BootROM 0.6 prüft den Flash-Inhalt.
2. „Micro-Init Booton“ 1.0.09 prüft beide Kopien und aktiviert die erste.
3. FreeRTOS 7.3.0 mit MicroInit 1.0.10 startet („QNAP 1.0.0“, kompiliert 03.07.2017; Image erstellt 22.03.2018).
4. Die Dateien aus der Tabelle unten werden der Reihe nach verarbeitet. Spätere Werte überschreiben frühere.

Freier Heap: 1648, Einheit vermutlich Bytes. Ein Netzwerk-Stack ist nicht erkennbar (**abgeleitet**).

## Flash

| Punkt | Befund | Status |
|---|---|---|
| Typ | Kennung `c2` / `2019`, laut früherer Analyse Macronix mit 32 MB | Kennung bestätigt (Log), Größe abgeleitet |
| Firmware-Kopien | `0x0` und `0x200000` | bestätigt (Log) |
| Zugriff | ab `0xb0000000` per `md` | für Teile der ersten Kopie bestätigt |

## Konfigurationsdateien

| Datei | Adresse | Bytes | Inhalt vorhanden |
|---|---|---|---|
| device (1) | `0xb01403ec` | 5357 | nein |
| device (2) | `0xb01418d9` | 37438 | nein |
| device_enable | `0xb01a6717` | 34 | ja |
| mapping | `0xb01a6739` | 11268 | nur Anfang |
| pizza | `0xb01a933d` | 172439 | nein |
| led_config | `0xb01d34d4` | 1760 | ja |
| eee_config | `0xb01d3bb4` | 1070 | ja |
| vlan_config | `0xb01d3fe2` | 5283 | ja |
| vlan_autoLeran | `0xb01d5485` | 120 | ja |
| port_autoLeran | `0xb01d54fd` | 3240 | ja |
| port_config | `0xb01d61a5` | 1699 | ja |
| fc_qos_config | `0xb01d6848` | 13422 | ja |
| jumbo_9216 | `0xb01d9cb6` | 1195 | ja |
| xfi_tx | `0xb01da161` | 713 | ja |

Adressen und Größen: **bestätigt** (`config list`). Die vorhandenen Dateien liegen dekodiert in `rohdaten/qsw-config/`. Das Image enthält laut Bootlog außerdem `sbus_master`, `serdes`, `swap`, `phy_fw_A1` und `microInit`; `config list` führt sie nicht auf.

`md 0xb01d34d0 28512` liest alles von `led_config` bis `xfi_tx` in rund 7 Sekunden (laut früherer Analyse). Der Dump wurde zweimal gelesen, ohne Widerspruch (**bestätigt** mit `werkzeuge/qsw_md_decode.py`).

Siehe auch: [Konsole](konsole.md), [VLAN-Register](vlan.md)

[Zurück zur Übersicht](../README.md)
