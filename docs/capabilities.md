# Capabilities

**In short:** The chip family can do considerably more than the device offers. The figures come from documents on the family and on sister chips and have **not been checked on the device**.

## Switch chip 98DX8312

Certainty throughout: **assumed** for this model.

| Function | Specification | Source |
|---|---|---|
| MAC learning | separate per VLAN (IVL); this device is set up for [shared learning](trunk-operation.md#mac-learning-is-shared-by-all-vlans) | MikroTik, Prestera in general |
| QoS | 8 queues per port, mapping of priorities, rate limits | MikroTik, Prestera in general |
| VLAN | 802.1Q and 802.1ad, 4k active VLANs | MikroTik, Prestera in general |
| MAC table | up to 32K; QNAP states 27K for this device | MikroTik (98DX8332), QNAP |
| ACL rules | 256 | MikroTik (98DX8332) |
| Maximum frame size | 10218 bytes; QNAP sets 9216 | MikroTik (98DX8332), `jumbo_9216` |
| LAG (up to 8 ports), mirroring, port isolation, storm control | available | MikroTik, Prestera in general |
| L3 | IPv4/IPv6 router, LPM tables | Marvell, 98DX83xx |
| Tunnels | VXLAN-GPE, NVGRE, Geneve, SPB | Marvell, 98DX83xx |
| Timestamps | PTP according to IEEE 1588v1/v2 | Marvell, 98DX83xx |
| Speeds | 1G, 2.5G, 5G, 10G, 20G, 40G | Marvell, 98DX83xx, possibly not every variant |

## Limits of the device

- The help shows no commands for VLAN, LAG or mirroring, only raw register access (**confirmed**, log; the help output has gaps).
- LACP or RSTP would need additional software, for which the free heap is practically insufficient (**derived**).

Sources: [Sources](sources.md)

See also: [98DX8312](chips/98dx8312.md), [88X3340](chips/88x3340p.md), [VLAN registers](vlan.md)

[Back to overview](../README.md)
