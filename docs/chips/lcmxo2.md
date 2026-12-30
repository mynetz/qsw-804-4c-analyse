# Logic device Lattice LCMXO2-1200UHC

**In short:** A programmable device near the LEDs. It presumably controls the port indicators.

- Type `LCMXO2-1200UHC` (MachXO2) with internal configuration memory: **confirmed** (marking, per earlier analysis).
- Controls the port LEDs: **assumed** (position on the board).
- Path of the LED data from the switch chip: open. `led_config` contains the LED settings of the PHYs (registers `0xf020`–`0xf023`) and switch registers from `0x21000000`; the latter could be an LED interface (**assumed**).

**Caution:** Do not connect JTAG, and do not erase or program the device.

See also: [Circuit board](../board.md), [Firmware](../firmware.md)

[Back to overview](../../README.md)
