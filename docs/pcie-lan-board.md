# LAN_BOARD slot

**In short:** In form and measurements, the empty slot matches the PCIe x1 standard. It was presumably meant for a plug-in card with a management processor. Nothing may be plugged in for now.

## Measurements on the unpowered device (per earlier analysis)

| Finding | Status |
|---|---|
| 36 contacts, 4 rows of 9 (A1–A18, B1–B18) | confirmed |
| Ground on A4, A12, A18, B4, B16, B18 | confirmed, matches the standard |
| B1, B2, A2, A3 connected (12 V group) | confirmed |
| A16, A17, B14, B15 not grounded (data) | confirmed |
| Capacitors at B14/B15 populated | confirmed (visual inspection) |
| Standard PCIe x1 pinout | derived |

Not reported: ground on A15, B7, B13. Open: connection of the 12 V group to the supply, 3.3 V on B8, A9, A10, traces to the switch chip, resistors on the clock A13/A14.

## Roles (assumed)

1. **Preferred:** The plug-in card carries the CPU and is the host. The PCIe x1 link in the boot log of the QSW-M1208-8C fits this.
2. The switch chip is the host and the card is a network adapter. The name fits this, but it would probably require internal CPU cores.

**Caution:** Connect neither a card nor a computer while voltages and roles are unclear.

See also: [98DX8312](chips/98dx8312.md#processors), [Circuit board](board.md)

[Back to overview](../README.md)
