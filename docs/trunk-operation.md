# Operation as a trunk switch

**In short:** The switch should pass tagged frames unchanged, and untagged frames should belong to one fixed VLAN. Whether this works out of the box has **not been measured** yet. Until then it should not be used between VLAN devices.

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

The test uses 1, 2, 10, 20, 30, 100 and 4094: the special case 1, low, typical and highest usable numbers. They exist only as tags in the test frames; nothing has to be configured on the computer or the switch.

## Rules for case 1

- The managed neighbouring devices determine the native VLAN. It must be the same on all trunk ports and must not be sent tagged anywhere.
- Do not use tag 1 until it has been tested: the switch presumably uses VLAN 1 internally, so tagged and untagged frames could mix.

## Acceptance tests

All open:

1. All test VLANs, both directions
2. Untagged traffic in parallel
3. No mixing between VLANs and untagged
4. Behaviour with tag 1
5. Large tagged frames, if used. Not possible with the current test adapters: their maximum MTU is 1500 and 1504 (**confirmed**, `ip -d link`)
6. Copper–copper, copper–SFP+, SFP+–SFP+
7. Behaviour directly after power-on
8. BPDUs from neighbouring devices

Tool: `tools/qsw_vlan_test.py`. It covers items 1 to 6 and part of 8, and has only been checked on virtual interfaces.

See also: [VLAN registers](vlan.md), [Ports](ports.md)

[Back to overview](../README.md)
