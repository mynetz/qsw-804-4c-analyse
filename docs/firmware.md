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
| Firmware copies | `0x0` and `0x200000` | confirmed (log) |
| Access | from `0xb0000000` using `md` | confirmed for parts of the first copy |

## Configuration files

| File | Address | Bytes | Content available |
|---|---|---|---|
| device (1) | `0xb01403ec` | 5357 | no |
| device (2) | `0xb01418d9` | 37438 | no |
| device_enable | `0xb01a6717` | 34 | yes |
| mapping | `0xb01a6739` | 11268 | beginning only |
| pizza | `0xb01a933d` | 172439 | no |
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

See also: [Console](console.md), [VLAN registers](vlan.md)

[Back to overview](../README.md)
