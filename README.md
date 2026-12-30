# QNAP QSW-804-4C: what is inside this switch?

**What is this device?** The QSW-804-4C is a network [switch](docs/glossary.md#switch): a box that connects computers and other devices by cable. It is fast (up to 10 gigabits per second) but has no user interface. You plug in cables, and that is all it is meant to do.

**Why is it interesting?** It is sold as a simple switch. According to the marking, however, it contains a chip that is also used in [managed switches](docs/glossary.md#managed-switch), which offer many settings. A maintenance connector inside makes it possible to watch the device at work.

**What should it do?** One thing above all: pass several separate networks over the same cable without mixing them. The technique is called [VLAN](docs/glossary.md#vlan).

**What is known, what is open?**

- Known: the main components, the startup sequence and many factory settings.
- Good news: **the switch passes VLAN markings through unchanged, straight out of the box.** This was measured between two of its ports.
- The chip family can do much more, but the device offers no practical way to use it, see [Capabilities](docs/capabilities.md).
- Open: whether the result also holds for the remaining ports, and whether the chip contains further processors.

**What is the benefit, and what are the risks?** The switch can be used in a VLAN network without any modification. It does not separate the networks itself, though: the devices connected to it must do that. Changing internal settings is therefore not necessary, and wrong changes could disrupt or damage the device. So far, the switch has therefore **only been read, never modified**.

## Status

2026-12-30: Existing findings taken over from the earlier analysis. VLAN measurement done: tagged frames pass unchanged, no configuration needed. Firmware backed up and evaluated, capabilities summarised.

## Contents

### Usage

- [Operation as a trunk switch](docs/trunk-operation.md): main goal, decision path, rules
- [VLAN registers](docs/vlan.md): what is known about the internal settings
- [Capabilities](docs/capabilities.md): what the chip can do and what the device can do
- [Console](docs/console.md): access and tested commands

### Technology

- [Hardware overview](docs/hardware.md)
- [Switch chip 98DX8312](docs/chips/98dx8312.md)
- [Copper PHY 88X3340](docs/chips/88x3340p.md)
- [Microcontroller](docs/chips/mcu.md)
- [Logic device LCMXO2](docs/chips/lcmxo2.md)
- [Circuit board](docs/board.md)
- [LAN_BOARD slot](docs/pcie-lan-board.md)
- [Ports](docs/ports.md)
- [Firmware](docs/firmware.md): startup, flash layout, configuration files

### Reference

- [Open questions](docs/open-questions.md)
- [Glossary](docs/glossary.md)
- [Sources](docs/sources.md)
- [Log](docs/log.md)

Raw data is in `raw-data/`, scripts are in `tools/`. The firmware itself is not included for copyright reasons; [this guide](docs/firmware.md#reading-the-firmware-yourself) explains how to read it from your own device.

## License

Copyright (c) 2026 Christian Grönke

- Scripts in `tools/`: [MIT](LICENSES/MIT.txt)
- Texts and measurement data (`README.md`, `docs/`, `raw-data/`): [CC BY 4.0](LICENSES/CC-BY-4.0.txt)

Messages and help texts of the device firmware quoted in the logs are excluded; they belong to their respective owners. This is an independent project, not affiliated with QNAP or Marvell. Product names are trademarks of their owners.
