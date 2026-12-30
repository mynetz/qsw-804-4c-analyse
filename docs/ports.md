# Ports

**In short:** The firmware uses eight internal ports, 4 to 11. Ports 4–7 are presumably the combo ports and 8–11 the pure SFP+ ports. Which socket belongs to which number has not been checked yet.

| Port | Finding | Status and evidence |
|---|---|---|
| 0–3 | not initialized | confirmed: commented out in `port_config`, boot log |
| 4–7 | combo ports, PHY addresses 4–7 | derived, sockets not assigned |
| 8–11 | pure SFP+ ports | derived, sockets not assigned |
| 5 | had a link when recorded: SGMII, 1G, full duplex | confirmed (log) |

`port_config` addresses PHYs 4–11 although no PHY answers at address 8. The firmware is presumably shared with a larger model.

## Further evidence from the files

- The boot log reports `type =3` for ports 4–7 and `type =1` for ports 8–11 (**confirmed**). This supports the split into two kinds of port; the meaning of the values is **assumed**.
- `xfi_tx` sets the transmit signals of ports 8–11 manually (**confirmed**). This fits directly attached SFP+ ports.
- `eee_config` and `fc_qos_config` address PHYs **0–7**, whereas `port_config` and `led_config` address 4–11 (**confirmed**). The earlier analysis mentions only 4–11. The files therefore presumably come from different templates.

## Port status before the VLAN test (2026-12-30)

- Exactly two ports have a link: port 5 at 10G (10GBase-KR) and port 7 at 1G (SGMII). **Confirmed**, `raw-data/console/2026-12-30-link-check.log`.
- `adapterA` reports 1G, so it is probably on port 7 and `adapterB` on port 5 (**derived** from the speeds). Both ports belong to the group 4–7, so this would be a copper–copper test if both use the RJ45 sockets.

See also: [88X3340](chips/88x3340p.md), [Firmware](firmware.md)

[Back to overview](../README.md)
