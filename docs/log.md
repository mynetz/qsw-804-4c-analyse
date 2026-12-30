# Log

**In short:** Chronology of the steps, newest first. The switch has only been read, never modified.

## 2026-12-30: Capabilities summarised

- Chip and device compared, see [Capabilities](capabilities.md).

## 2026-12-30: PHY capabilities and hidden commands

- Speeds and EEE read from the PHY, see [88X3340](chips/88x3340p.md#capabilities-read-from-registers).
- Undocumented commands and a second dangerous startup key found, see [Console](console.md).

## 2026-12-30: Configuration files and registers

- All configuration files evaluated, see [Firmware](firmware.md#what-the-files-do).
- Port properties confirmed live; VLANs 100 and 4094 are not set up, see [VLAN registers](vlan.md#why-tags-pass).

## 2026-12-30: Firmware backup

- Both firmware copies read, identical apart from 224 bytes in the boot loader, see [Firmware](firmware.md#backup).
- Flash address 0 is at `0xb0100000`, not `0xb0000000`.

## 2026-12-30: Research on the switch chip

- The Linux driver does not support ID `0xc81c`; new, unverified hints at internal ARM cores, see [98DX8312](chips/98dx8312.md#processors).
- MikroTik's figures for the 98DX8332 checked against the source: 256 ACL rules, 32K MAC addresses, 10218 bytes.

## 2026-12-30: VLAN measurement through the switch

- Tagged frames pass unchanged (case 1), see [Trunk operation](trunk-operation.md#result-2026-12-30).

## 2026-12-30: MAC learning

- Addresses are learned jointly for all VLANs, see [Trunk operation](trunk-operation.md#mac-learning-is-shared-by-all-vlans).

## 2026-12-30: PHY assignment

- Port and PHY numbers run in opposite directions, contrary to the earlier analysis, see [Ports](ports.md#port-and-phy-numbers-run-in-opposite-directions).

## 2026-12-30: MIB counters

- Reading clears the counters, see [Console](console.md#notes).

## 2026-12-30: Port status before the VLAN test

- First new access to the switch, read only: exactly two ports have a link, see [Ports](ports.md).

## 2026-12-30: Wiki translated to English

- All pages translated, files and folders renamed. Earlier commit messages remain in German.

## 2026-12-30: Evaluation of existing files (new findings)

- Port types in the boot log and PHY addresses 0–7 found in two files, see [Ports](ports.md).
- Encoding of the frame size derived, see [VLAN registers](vlan.md#frame-size).
- `fc_qos_config` writes the port properties again with the same values, see [VLAN registers](vlan.md#port-properties).
- Device ID deviates: the log shows `0xc81c0`, see [98DX8312](chips/98dx8312.md#device-id).

## 2026-12-30: Takeover of the existing state

- Firmware files and memory dumps are not included; [Firmware](firmware.md#reading-the-firmware-yourself) explains how to read them.
- All topic pages created from the earlier analysis and checked against log and configuration files where possible.
- Configuration files decoded again from the log, result byte-identical.
- Raw data and tools copied. Memory dumps in the console log are replaced by a note with the number of lines.
- Repository created.

[Back to overview](../README.md)
