# Operation as a trunk switch

**In short:** The switch passes tagged frames unchanged out of the box (case 1). It can be used as a trunk switch **without any configuration**. Untagged frames stay untagged; the neighbouring devices decide which VLAN they belong to. Tested between two ports so far.

## Result (2026-12-30)

Measured between switch ports 5 (10G) and 7 (1G), both directions. All **confirmed**; files are in `raw-data/vlan-test/`. Interface names and MAC addresses of the test adapters were replaced there by placeholders (`adapterA`, `adapterB`); nothing else was changed.

| Test | Result | Evidence |
|---|---|---|
| Untagged and tags 1, 2, 10, 20, 30, 100, 4094 | unchanged | `2026-12-30-vlan-test-1.txt` |
| All VLAN IDs 1–4094, broadcast and unicast | identical byte for byte | `2026-12-30-exact-test.txt` |
| Priorities 0–7, priority tag (VID 0), double tags (`8100`/`8100`, `88a8`/`8100`) | identical | same file |
| 1500-byte payload, untagged and VLAN 10 | identical | same file |
| Frames to the STP, LACP, 802.1X and LLDP addresses | passed through, identical | same file |
| 1,000,000 frames per direction, untagged | none lost or damaged | `2026-12-30-loss-test-1M.txt` |

The switch counters match the test frames exactly (4118 broadcast and 44156 unicast on each port, `2026-12-30-console-after.log`), so the traffic really crossed the switch. A control measurement with a direct cable was skipped: it would only be needed to explain dropped or changed frames.

## MAC learning is shared by all VLANs

A MAC address learned in one VLAN also applies in all others and to untagged frames (**confirmed**, 5 of 5 attempts for each combination and direction, `raw-data/vlan-test/2026-12-30-learning-test.txt`). The switch therefore behaves as if it did not evaluate the tags at all.

- Unproblematic: a router with one cable that uses the same MAC in all VLANs.
- Problematic: the same MAC appears in different VLANs on **different ports**, for example a router with separate cables per VLAN and one shared MAC, or a device bridging two VLANs. Frames may then go to the wrong port (**derived**).

## Decision path

The test script prints its results in German.

| Result | Meaning | Path |
|---|---|---|
| `UNVERAENDERT` (unchanged) | case 1: trunk works without configuration | use as is, rules below |
| `VERWORFEN` (dropped) | case 2: switch does not know the VLAN | 2a or 2b |
| `TAG ENTFERNT` (tag removed) | case 3: networks would be mixed | do not use, 2a or 2b |

- **2a, create VLANs:** entries like those of VLAN 1 for each VLAN, output tagged. As currently understood, 44 register values per VLAN. The value for "tagged" is unknown.
- **2b, disable tag recognition:** the switch treats everything as untagged. Presumably few registers, but MAC learning is shared by all VLANs. Only an idea, the register is unknown.

Both need write access, which requires approval, and would presumably have to be repeated after every start.

## Test VLANs

The IDs exist only as tags in the test frames; nothing was configured on the computer or the switch.

## Rules for operation

- The managed neighbouring devices determine the native VLAN. It must be the same on all trunk ports and must not be sent tagged anywhere.
- Every port receives the broadcasts of every VLAN. The switch separates nothing by itself; only connect devices that may see all VLANs.
- Connect each router or managed switch with a single cable carrying all VLANs, see [MAC learning](#mac-learning-is-shared-by-all-vlans).
- Tag 1 stays tagged and separate on the cable. The fear that it would be mixed with untagged frames is **refuted** for the tested path. Neighbouring devices often use VLAN 1 as their native VLAN, so other numbers are still the simpler choice.

## Acceptance tests

| # | Test | Status |
|---|---|---|
| 1 | All VLANs, both directions | passed |
| 2 | Untagged traffic | passed, but one after the other, not in parallel |
| 3 | No mixing between VLANs and untagged | passed: each frame arrived only with its own tag |
| 4 | Tag 1 | passed unchanged |
| 5 | Large tagged frames | open, the test adapters allow an MTU of at most 1500 and 1504 (`ip -d link`) |
| 6 | Copper–SFP+ and SFP+–SFP+ | not planned, no SFP+ devices available; only ports 5 and 7 tested |
| 7 | Directly after power-on | open; case 1 needs no script, so no unconfigured phase is expected |
| 8 | BPDUs | destination address passed, real STP operation open |

Tools: `tools/qsw_vlan_test.py`, `qsw_exact_test.py`, `qsw_loss_test.py`, `qsw_learning_test.py`.

See also: [VLAN registers](vlan.md), [Ports](ports.md)

[Back to overview](../README.md)
