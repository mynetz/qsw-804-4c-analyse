# Capabilities

**In short:** The chip family can do much more than this device offers. As delivered, the device is a fast switch that passes VLAN tags. Everything beyond that would require register access without documentation or an additional CPU with software.

"Chip" and "device" are kept apart: that the chip can do something does not mean this device can.

## Switch chip 98DX8312

Chip data come from the family or sister chips and are **assumed** for this model unless noted otherwise. "Register" means: could be set over the console if the registers were known.

| Function | Chip | Used by QNAP firmware | Usable in this device | Evidence |
|---|---|---|---|---|
| Passing VLAN tags | yes | yes, all 4094 | **yes, confirmed** | [measurement](trunk-operation.md#result-2026-12-30) |
| VLAN separation per port | 802.1Q, 4k active VLANs | no, only VLAN 1 | register, partly known | MikroTik, [VLAN registers](vlan.md) |
| Q-in-Q | 802.1ad | no | double tags pass, **confirmed**; adding tags unknown | MikroTik, measurement |
| MAC table | up to 32K; QNAP states 27K | yes, shared by all VLANs | size not checked | MikroTik (98DX8332), QNAP |
| Frame size | 10218 bytes | 9216 | set, not tested | MikroTik (98DX8332), `jumbo_9216` |
| Static LAG | up to 8 ports | no | register, unknown | MikroTik |
| Mirroring, port isolation | yes | no | register, unknown | MikroTik |
| ACL | 256 rules | no | register, unknown | MikroTik (98DX8332) |
| Storm control | yes | not recognizable | register, unknown | MikroTik |
| QoS | 8 queues per port | yes | factory setting, effect not measured | MikroTik, `fc_qos_config` |
| L3 routing | IPv4/IPv6, LPM tables | no | practically no, needs a CPU with software | Marvell, 98DX83xx |
| Tunnels | VXLAN-GPE, NVGRE, Geneve, SPB | no | practically no | Marvell, 98DX83xx |
| Timestamps (PTP) | IEEE 1588v1/v2 | no | practically no | Marvell, 98DX83xx |
| 20G, 40G | yes, possibly not every variant | modes named in the firmware (**confirmed**) | no matching ports | Marvell, firmware text |
| LACP, RSTP | need software | no | no, only about 1.6 KB of memory free (**confirmed**; unit derived) | `heap` |
| Internal ARM cores | open | no | open | [98DX8312](chips/98dx8312.md#processors) |
| PCIe | probably yes | not recognizable | slot not fitted | [LAN_BOARD](pcie-lan-board.md) |

## Copper PHY 88X3340

| Function | Chip | Device | Certainty |
|---|---|---|---|
| 100M to 10G including 2.5G and 5G | yes | yes; 1G and 10G links seen | confirmed |
| Energy saving (EEE) | yes | offered at all speeds from 100M | confirmed |
| Temperature sensor | yes, per Linux driver | off | derived |
| MACsec, PTP | P variant only | not used by the firmware | assumed |

Details: [88X3340](chips/88x3340p.md)

## Other components

| Component | Finding |
|---|---|
| [Microcontroller](chips/mcu.md) | type unknown, marking needed |
| [LCMXO2](chips/lcmxo2.md) | presumably LEDs only |

Sources: [Sources](sources.md)

See also: [98DX8312](chips/98dx8312.md), [Trunk operation](trunk-operation.md), [VLAN registers](vlan.md)

[Back to overview](../README.md)
