# Console

**In short:** The firmware accepts text commands over a serial port. Reading is tried and tested. Writing commands have never been used and require explicit approval.

## Access

- `/dev/ttyUSB0`, 115200 8N1, no flow control, prompt `> `. **Confirmed** (log).
- Only one program may use the port at a time.
- The device belongs to `root:dialout`. Membership in `dialout` is sufficient, `sudo` is not needed. **Confirmed** (2026-12-30).
- For scripted reading use `tools/qsw_read.py`, which only accepts read commands.

```
picocom --baud 115200 --databits 8 --parity n --stopbits 1 --flow n \
  --noreset --imap lfcrlf --logfile qnap-console.log /dev/ttyUSB0
```

Quit with `C-a C-x`. Send commands one at a time and wait for the prompt: characters are missing from the help output (**confirmed**, log). Read important dumps twice and compare them.

## Tested read commands

| Command | Effect |
|---|---|
| `show version` | firmware version and date |
| `show interfaces status all` | status of all ports |
| `show interfaces status ethernet 0/5` | status of one port |
| `config list` | configuration files with address and size |
| `heap` | free memory |
| `mib-cnt 5` | receive counters of a port |
| `md <address> <bytes>` | dump memory, length in decimal, 32-bit little-endian words |
| `reg r <address>` | read a switch register |
| `xsmireg r <if> <phy> <device> <register>` | read a PHY register |

Evidence for all: `raw-data/qnap-console.log`. `show interfaces serdes ethernet 0/5` fails, the correct syntax is unknown.

## Dangerous commands

- **Never:** `i2c w` (can permanently change EEPROMs) and the `x` key during startup (Xmodem image upload). Also never press `r` during startup: it **replaces the boot loader** (**confirmed**, text in the boot loader: "Press r to replace booton via Xmodem"; not shown in the recorded boot log).
- **Only with approval:** `w`, `wr`, `wrd`, `mw`, `reg w`, `xsmireg w`, `config run`, `port`, `ap_oper`, `interface`, `reset`.
- Use `md` only on known flash addresses. Invalid addresses may crash the firmware (**assumed**).

## Commands not listed in the help

Found as text in the firmware, **not tried**: `i2c probe [channel]`, `device_enable [dev] [0|1]`, `delay`, `config rerun`, and `wrd` with the form `devNum portGroup address data mask [DFX]`. `i2c probe` would scan the bus and must not be used without approval.

## Notes

- `wrd` appears in the configuration files but not in the help. Whether it works interactively is untested.
- Numbers without `0x` are read as **hexadecimal** by `xsmireg` (**derived**: device `31` returned `0xffff`, `0x1f` the expected values). `md` lengths are decimal. Always write `0x`.
- Reading with `mib-cnt` **clears the counters** (**confirmed**: after the first reading, the second showed exactly the 4118 broadcast and 44156 unicast frames sent in between, `raw-data/vlan-test/2026-12-30-console-*.log`).
- Port 5 counts at `0x12001400` (**confirmed**, log); port 7 at `0x12001C00` (**confirmed**). Both fit `0x12000000 + port × 0x400` (**derived**).

See also: [Firmware](firmware.md), [VLAN registers](vlan.md)

[Back to overview](../README.md)
