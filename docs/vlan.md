# VLAN registers

**In short:** Out of the box the firmware sets up only VLAN 1, with all ports. Tagged frames nevertheless pass unchanged, as [measured](trunk-operation.md#result-2026-12-30). See [Why tags pass](#why-tags-pass). All meanings on this page are derived, as Marvell's documentation was not available.

## Tables

The values are **confirmed** (file or live read), the meanings are **assumed**.

| Address for VLAN 1 | Spacing per VLAN | Meaning | Value |
|---|---|---|---|
| `0x032c0010` | `0x10` | properties, 4 words | see below |
| `0x03280010` | `0x10` | members, probably ingress, 33 bits | `0xffffffff 0x1` live, rest 0 per file |
| `0x4b000040` | probably `0x40` | members, probably egress, 34 bits, 9 words | `0xffffffff 0x3` live, rest 0 per file |
| `0x3b000080` | probably `0x80` | tagging, 24 words, probably 3 bits per port | 0 per file, probably untagged |
| `0x03218004` | probably `0x4` | unknown, possibly spanning tree group | 0 per file |
| `0x4b400004` | probably `0x4` | unknown | 0 per file |
| `0x4b440004` | probably `0x4` | unknown | 0 per file |

## Properties of VLAN 1

Read live (**confirmed**): `0x00000003 0x003ffc20 0x00004000 0x00001ffe`.

The second word (`0x032c0014`) is overwritten several times during startup (**confirmed**):

| File | Value |
|---|---|
| vlan_config | `0x003ffc18` |
| vlan_autoLeran | `0x003ffc10` |
| port_autoLeran | `0x003ffc08`, then `0x003ffc00` |
| jumbo_9216 | `0x003ffc20` |

**Assumed:** bits 3 and 4 concern MAC learning, bit 5 the frame size. New VLANs should use the live value.

VLAN 2 (`0x032c0020`, `0x4b000080`) reads 0 (**confirmed**), so it presumably does not exist.

## Port properties

`0x01210000 + port × 0x10`, per `vlan_config` always `0x04004000 0x30008000 0x00000200 0x00000000`. This presumably contains the PVID. Candidates for PVID 1: word 0 bit 14 or 26, word 1 bit 15, 28 or 29, word 2 bit 9.

`fc_qos_config` later writes the same 128 values again without any difference (**confirmed**, file comparison). None of the files processed after it changes these addresses. The live values should therefore match `vlan_config` (**confirmed** by reading ports 4, 5 and 7 live, `raw-data/console/2026-12-30-task-A-F.log`).

## Tag types

`device (2)` enters the known tag types `0x88a8` and `0x8100` (`0x1700039c`, `0x170003a0`, `0x170003a4` and matching addresses at `0x6800…` and `0x6900…`). Live values match (**confirmed**). This is probably the table meant by idea 2b in [Trunk operation](trunk-operation.md#decision-path) (**assumed**). It is not needed, because tags pass anyway.

## Why tags pass

VLANs 100 and 4094 are not set up either (`0x032c0640` and `0x032cffe0` read 0, **confirmed**), yet their frames pass, and [MAC learning is shared](trunk-operation.md#mac-learning-is-shared-by-all-vlans). The switch therefore probably assigns **every** frame to VLAN 1 regardless of its tag and leaves the tag untouched (**derived**). Which bit in the port properties does this is unknown.

## Frame size

`jumbo_9216` sets three places that all work out to 9216 bytes (**derived**):

- `0x10000000 + port × 0x1000`: `(0xc801 & 0x7ffc) >> 2 = 4608`, times 2 = 9216, for ports 0–11
- `0x100c0004 + port × 0x1000`: `0x1200 = 4608`, times 2 = 9216, for ports 0–11
- `0x03000140`, upper 16 bits: `0x2400 = 9216`

The last one is presumably a size profile that bit 5 of the VLAN properties refers to. This supports the assumption above. A new VLAN without this bit might have a smaller limit.

See also: [Trunk operation](trunk-operation.md), [Firmware](firmware.md), [Console](console.md)

[Back to overview](../README.md)
