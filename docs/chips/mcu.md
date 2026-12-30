# Microcontroller

**In short:** Besides the switch chip there appears to be a second small computer with its own maintenance connectors. Its type and purpose are unknown.

| Observation | Interpretation | Status |
|---|---|---|
| Connector `MCU_DEBUG_CONSOLE` | separate debug console | label confirmed (visual inspection), function assumed |
| Connector `MCU_ISP` | programming connector | label confirmed (visual inspection), function assumed |
| Purpose | fan, LEDs, monitoring or power-on sequence | assumed |

**Caution:** Do not connect `MCU_ISP`, a programmer could erase the device. Connect `MCU_DEBUG_CONSOLE` only with approval, listening only at first, after measuring the signal level and without VCC.

See also: [Circuit board](../board.md)

[Back to overview](../../README.md)
