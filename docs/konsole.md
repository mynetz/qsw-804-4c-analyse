# Konsole

**Kurz gesagt:** Über eine serielle Schnittstelle nimmt die Firmware Textbefehle an. Lesen ist erprobt. Schreibende Befehle wurden nie benutzt und brauchen eine ausdrückliche Zustimmung.

## Zugang

- `/dev/ttyUSB0`, 115200 8N1, keine Flusskontrolle, Prompt `> `. **Bestätigt** (Log).
- Nur ein Programm darf die Schnittstelle nutzen.
- Das Gerät gehört `root:dialout`; ohne Gruppe `dialout` ist `sudo` nötig. **Bestätigt** (30.12.2026).

```
sudo picocom --baud 115200 --databits 8 --parity n --stopbits 1 --flow n \
  --noreset --imap lfcrlf --logfile qnap-console.log /dev/ttyUSB0
```

Beenden mit `C-a C-x`. Befehle einzeln senden und auf den Prompt warten: In der Hilfe-Ausgabe fehlen Zeichen (**bestätigt**, Log). Wichtige Dumps zweimal lesen und vergleichen.

## Geprüfte Lesebefehle

| Befehl | Wirkung |
|---|---|
| `show version` | Version und Datum der Firmware |
| `show interfaces status all` | Status aller Ports |
| `show interfaces status ethernet 0/5` | Status eines Ports |
| `config list` | Konfigurationsdateien mit Adresse und Größe |
| `heap` | freier Speicher |
| `mib-cnt 5` | Empfangszähler eines Ports |
| `md <adresse> <bytes>` | Speicher ausgeben, Länge dezimal, 32-Bit-Wörter Little-Endian |
| `reg r <adresse>` | Switch-Register lesen |
| `xsmireg r <if> <phy> <device> <register>` | PHY-Register lesen |

Beleg für alle: `rohdaten/qnap-console.log`. `show interfaces serdes ethernet 0/5` schlägt fehl, die Syntax ist unbekannt.

## Gefährliche Befehle

- **Nie:** `i2c w` (kann EEPROMs dauerhaft ändern) und Taste `x` beim Start (Xmodem, vermutlich Firmware-Upload).
- **Nur mit Zustimmung:** `w`, `wr`, `wrd`, `mw`, `reg w`, `xsmireg w`, `config run`, `port`, `ap_oper`, `interface`, `reset`.
- `md` nur auf bekannte Flash-Adressen. Ungültige Adressen können die Firmware zum Absturz bringen (**vermutet**).

## Offen

- `wrd` steht in den Konfigurationsdateien, aber nicht in der Hilfe. Ob es interaktiv geht, ist ungetestet.
- Port 5 zählt bei `0x12001400` (**bestätigt**, Log); `0x12000000 + Port × 0x400` ist **vermutet**.

Siehe auch: [Firmware](firmware.md), [VLAN-Register](vlan.md)

[Zurück zur Übersicht](../README.md)
