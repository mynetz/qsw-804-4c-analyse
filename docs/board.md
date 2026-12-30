# Circuit board

**In short:** The top side has unpopulated positions for a second copper PHY and a slot. This suggests a layout shared with larger models. The underside has not been inspected yet.

All observations come from visual inspection of the top side (per earlier analysis).

| Observation (confirmed) | Interpretation (assumed) |
|---|---|
| Empty position for a second PHY | layout shared with a model with 8 combo ports (QSW-1208-8C or QSW-M1208-8C); fits addresses 8–11 in `port_config` |
| Unpopulated slot `LAN_BOARD` | see [LAN_BOARD](pcie-lan-board.md) |
| Connector `Aldrin Console` | serial console of the switch chip, probably the one already in use |
| Connectors `MCU_DEBUG_CONSOLE`, `MCU_ISP` | see [Microcontroller](chips/mcu.md) |
| `LCMXO2-1200UHC` near the LEDs | see [LCMXO2](chips/lcmxo2.md) |
| Connector `SPI_FW_PRGM` | programming connector of the firmware flash, a possible route for backup and recovery |

That the M series uses the same board is plausible but not proven. Missing positions for CPU, DDR3 and NAND would not contradict it if the CPU sits on a plug-in card.

See also: [Hardware overview](hardware.md)

[Back to overview](../README.md)
