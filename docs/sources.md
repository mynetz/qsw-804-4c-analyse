# Sources

**In short:** External sources from the earlier analysis. Unless a date is given, they were not retrieved again; no earlier retrieval date is recorded.

| Short name | Source | Used for |
|---|---|---|
| Linux PHY | Linux kernel, `drivers/net/phy/marvell10g.c` and `include/linux/marvell_phy.h` | PHY IDs, port count, firmware and temperature registers |
| QNAP | [QSW-804-4C specifications](https://www.qnap.com/en/product/qsw-804-4c/specs) | device data |
| Linux prestera | [`prestera_pci.c`](https://github.com/torvalds/linux/blob/master/drivers/net/ethernet/marvell/prestera/prestera_pci.c), retrieved 2026-12-30 | supported device IDs |
| 98DX8212 | [Product brief](https://www.canardwifi.com/wp-content/cwuploads/marvell-switching-prestera-98dx8212-product-brief-2015-05.pdf) | related chip with ARM cores |
| 98DX83xx | [Product brief](https://www.marvell.com/content/dam/marvell/en/public-collateral/switching/marvell-switching-prestera-98dx83xx-product-brief-2016-12.pdf) | capabilities of the chip family |
| MikroTik | [Prestera chip features](https://manual.mikrotik.com/docs/bridging-and-switching/marvell-prestera-switch-chip-features/), retrieved 2026-12-30 | table sizes, VLAN, ACL |
| M1208 boot log | [OpenWrt forum](https://forum.openwrt.org/t/how-to-recover-rootfs-on-u-boot-based-appliance/119971) | CPU and PCIe of the QSW-M1208-8C |
| Parts list | [Avnet/Marvell](https://my.avnet.com/wcm/connect/649bb534-ea2b-4d49-97ae-b997e764b0cd/marvell-reach-svhc-rohs-statement-feb-2023.pdf?MOD=AJPERES&CVID=ov3ZIJd&attachment=false&id=1682619955377) | package codes |
| 88X33x0P | [Product brief](https://wifimag.ro/pdf/Marvell-88X3310P.pdf) | copper PHY |
| M1208 dealer | [Anfatech](https://anfatech.com.vn/product/qsw-m1208-8c/) | chip named for the QSW-M1208-8C |
| 98DX83xx PR | [Marvell press release](https://www.marvell.com/company/newsroom/marvell-introduces-feature-rich-10gbe-aggregation-switch.html) | says nothing about a CPU |
| 98DX83xx page | [Marvell](https://marvell.com/products/switching/prestera-dx/98dx83xx.html), access refused on 2026-12-30 | reported to mention integrated Arm cores |
| Avnet summary | [Avnet](https://www.avnet.com/wps/portal/silica/products/product-highlights/2017/marvell-prestera-dx-ethernet-switch-family/), access refused on 2026-12-30 | reported to mention integrated Arm cores |

Checked without result (per earlier analysis): Marvell Product Selector Guide 2016 and its newer edition contain no entry for 98DX83xx.

[Back to overview](../README.md)
