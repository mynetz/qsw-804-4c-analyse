# Open questions

**In short:** What still needs to be clarified. Items that matter for the main goal come first.

## Main goal

- Do the results also apply to jumbo frames and to real STP operation? The SFP+ ports cannot be tested, as no SFP+ devices are available. See [Trunk operation](trunk-operation.md#acceptance-tests).
- Which register makes the switch pass tags unchanged? See [VLAN registers](vlan.md#why-tags-pass).
- Where in the port properties is the PVID? See [VLAN registers](vlan.md#port-properties).
- Which value means "tagged" in the tagging table? See [VLAN registers](vlan.md).

## Hardware

- Does the switch chip have further usable processor cores? See [98DX8312](chips/98dx8312.md#processors).
- What does the final zero in `0xc81c0` stand for? See [98DX8312](chips/98dx8312.md#device-id).
- Is the PHY really the P variant with MACsec and PTP? See [88X3340](chips/88x3340p.md).
- Which microcontroller is fitted and what does it do? See [Microcontroller](chips/mcu.md).
- How does the LED data reach the CPLD? See [LCMXO2](chips/lcmxo2.md).
- What is on the underside of the board? See [Circuit board](board.md).
- Which side is the host on the `LAN_BOARD` slot? See [LAN_BOARD](pcie-lan-board.md).
- Do port 4 and PHY 7, and port 6 and PHY 5, belong together? Which socket belongs to which port? See [Ports](ports.md).

## Firmware and console

- Why does boot loader copy 1 read differently in 224 bytes? See [Firmware](firmware.md#backup).
- Which checksum do the image files use? See [Firmware](firmware.md#backup).
- Does `wrd` work interactively? See [Console](console.md).

[Back to overview](../README.md)
