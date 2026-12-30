# Firmware

**In short:** At power-on the switch loads a small firmware from flash and works through a fixed list of settings files. The flash holds two copies of the firmware. All settings are factory defaults; no way to save custom settings is known.

## Startup sequence

**Confirmed** by the boot log in `raw-data/qnap-console.log`:

1. BootROM 0.6 validates the flash content.
2. "Micro-Init Booton" 1.0.09 checks both copies and activates the first.
3. FreeRTOS 7.3.0 with MicroInit 1.0.10 starts ("QNAP 1.0.0", compiled 2017-07-03; image created 2018-03-22).
4. The files in the table below are processed in order. Later values overwrite earlier ones.

Free heap: 1648, unit presumably bytes. No network stack is apparent (**derived**).

## Flash

| Item | Finding | Status |
|---|---|---|
| Type | ID `c2` / `2019`; per earlier analysis Macronix, 32 MB | ID confirmed (log), size derived |
| Read window | flash address 0 appears at `0xb0100000` with `md` | derived: the boot loader header `CM3I` sits exactly there and again 2 MB later, matching "bootloader @0x0" and "@0x200000" in the boot log |
| Below the window | `0xb0000000`–`0xb00fffff` reads only zeros | confirmed, presumably not flash |

This corrects the earlier analysis, which took `0xb0000000` as the start.

| Flash address | `md` address | Content |
|---|---|---|
| `0x000000` | `0xb0100000` | boot loader, copy 1 |
| `0x040000`–`0x0da42a` | `0xb0140000` | firmware image, copy 1 (19 files) |
| `0x200000` | `0xb0300000` | boot loader, copy 2 |
| `0x240000`–`0x2da42a` | `0xb0340000` | firmware image, copy 2 |

The areas in between are empty (`ff`).

## Backup

Read with `tools/qsw_flash_dump.py` on 2026-12-30. The files are in `raw-data/firmware/`, which Git ignores because the content belongs to QNAP and Marvell. They are not part of this repository.

| File | `md` range | Bytes | SHA-256 |
|---|---|---|---|
| `copy1.bin` | `0xb0000000`–`0xb01fffff` | 2097152 | `d15ebccd4078bfb94226f628a2963d418b5fea1b8db145882ef398d4cd4edd61` |
| `copy2.bin` | `0xb0200000`–`0xb03fffff` | 2097152 | `c297036164f3b0f32d8329fea73682c3a2acbae96ca40ab600790fef7f03315f` |

- Both firmware images are identical byte for byte (**confirmed**), which also rules out read errors in practice.
- Boot loader copy 2 passes its own CRC32 `0xe0df7225` (**confirmed**).
- Boot loader copy 1 differs in 224 bytes (`0x20`–`0xff`), read twice with the same result. As read, its CRC32 fails; with the 224 bytes of copy 2 it passes (**confirmed**). The boot log nevertheless calls copy 1 "OK". These bytes look like a table of flash chip settings, perhaps overlaid while reading (**assumed**). For a restore, use the bytes of copy 2.
- The checksum method of the image files is unknown; the usual CRC32 variants do not match.
- Only about 4 of 32 MB were read. A spot check at `0xb0400000` was empty.

A restore has never been tested.

## Configuration files

| File | Address | Bytes | Content available |
|---|---|---|---|
| device (1) | `0xb01403ec` | 5357 | yes |
| device (2) | `0xb01418d9` | 37438 | yes |
| device_enable | `0xb01a6717` | 34 | yes |
| mapping | `0xb01a6739` | 11268 | yes |
| pizza | `0xb01a933d` | 172439 | yes |
| led_config | `0xb01d34d4` | 1760 | yes |
| eee_config | `0xb01d3bb4` | 1070 | yes |
| vlan_config | `0xb01d3fe2` | 5283 | yes |
| vlan_autoLeran | `0xb01d5485` | 120 | yes |
| port_autoLeran | `0xb01d54fd` | 3240 | yes |
| port_config | `0xb01d61a5` | 1699 | yes |
| fc_qos_config | `0xb01d6848` | 13422 | yes |
| jumbo_9216 | `0xb01d9cb6` | 1195 | yes |
| xfi_tx | `0xb01da161` | 713 | yes |

Addresses and sizes: **confirmed** (`config list`). The available files are decoded in `raw-data/qsw-config/`. According to the boot log the image also contains `sbus_master`, `serdes`, `swap`, `phy_fw_A1` and `microInit`; `config list` does not show them.

`md 0xb01d34d0 28512` reads everything from `led_config` to `xfi_tx` in about 7 seconds (per earlier analysis). The dump was read twice without contradictions (**confirmed** with `tools/qsw_md_decode.py`).

### What the files do

All are plain lists of register writes (**confirmed**). Meanings are **derived** from values and names.

| File | Content |
|---|---|
| device (1), (2) | basic setup, marked "CPSS baseline version: 4.2.124" (Marvell's driver package), includes the [VLAN tag types](vlan.md#tag-types) |
| mapping | assignment of ports to internal resources |
| pizza | 4206 lines, probably the time slots for the port bandwidths |
| fc_qos_config | flow control, queues, priorities |
| eee_config | energy saving (EEE) in the PHY |
| led_config | LED behaviour |
| jumbo_9216 | [frame size](vlan.md#frame-size) |
| xfi_tx | transmit signals of the SFP+ ports |

None contains comments on VLAN or PVID.

### Texts in the firmware

- No commands or messages for VLAN, LAG, mirroring, spanning tree or LACP (**confirmed**, text search in the image).
- No mention of Linux, U-Boot, DDR or PCIe. "msys" appears only in the interrupt messages `Interrupt to msys generated` and `doorbell from MSYS` (**confirmed**).

See also: [Console](console.md), [VLAN registers](vlan.md)

[Back to overview](../README.md)
