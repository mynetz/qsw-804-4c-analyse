# VLAN-Register

**Kurz gesagt:** Ab Werk richtet die Firmware nur VLAN 1 ein, mit allen Ports. Wie der Switch getaggte Frames behandelt, ist daraus nicht sicher ablesbar und muss gemessen werden. Alle Bedeutungen auf dieser Seite sind abgeleitet, Marvells Dokumentation lag nicht vor.

## Tabellen

Die Werte sind **bestätigt** (Datei oder Live-Abfrage), die Bedeutungen **vermutet**.

| Adresse VLAN 1 | Abstand je VLAN | Bedeutung | Wert |
|---|---|---|---|
| `0x032c0010` | `0x10` | Eigenschaften, 4 Wörter | siehe unten |
| `0x03280010` | `0x10` | Mitglieder, wohl Eingang, 33 Bits | `0xffffffff 0x1` live, Rest laut Datei 0 |
| `0x4b000040` | wohl `0x40` | Mitglieder, wohl Ausgang, 34 Bits, 9 Wörter | `0xffffffff 0x3` live, Rest laut Datei 0 |
| `0x3b000080` | wohl `0x80` | Tagging, 24 Wörter, wohl 3 Bits je Port | laut Datei 0, wohl ungetaggt |
| `0x03218004` | wohl `0x4` | unbekannt, evtl. Spanning-Tree-Gruppe | laut Datei 0 |
| `0x4b400004` | wohl `0x4` | unbekannt | laut Datei 0 |
| `0x4b440004` | wohl `0x4` | unbekannt | laut Datei 0 |

## Eigenschaften von VLAN 1

Live gelesen (**bestätigt**): `0x00000003 0x003ffc20 0x00004000 0x00001ffe`.

Das zweite Wort (`0x032c0014`) wird beim Start mehrfach überschrieben (**bestätigt**):

| Datei | Wert |
|---|---|
| vlan_config | `0x003ffc18` |
| vlan_autoLeran | `0x003ffc10` |
| port_autoLeran | `0x003ffc08`, dann `0x003ffc00` |
| jumbo_9216 | `0x003ffc20` |

**Vermutet:** Bits 3 und 4 betreffen das MAC-Lernen, Bit 5 die Framegröße. Für neue VLANs wäre der Live-Wert zu übernehmen.

VLAN 2 (`0x032c0020`, `0x4b000080`) liest 0 (**bestätigt**) und ist demnach vermutlich nicht angelegt.

## Port-Eigenschaften

`0x01210000 + Port × 0x10`, laut `vlan_config` je `0x04004000 0x30008000 0x00000200 0x00000000`. Darin steckt vermutlich die PVID. Kandidaten für PVID 1: Wort 0 Bit 14 oder 26, Wort 1 Bit 15, 28 oder 29, Wort 2 Bit 9.

`fc_qos_config` schreibt dieselben 128 Werte später noch einmal, ohne Unterschied (**bestätigt**, Dateivergleich). Unter den danach verarbeiteten Dateien ändert keine diese Adressen. Die Live-Werte sollten also denen aus `vlan_config` entsprechen (**abgeleitet**, noch nicht live gelesen).

## Framegröße

`jumbo_9216` setzt drei Stellen, die alle rechnerisch 9216 Bytes ergeben (**abgeleitet**):

- `0x10000000 + Port × 0x1000`: `(0xc801 & 0x7ffc) >> 2 = 4608`, mal 2 = 9216, für Port 0–11
- `0x100c0004 + Port × 0x1000`: `0x1200 = 4608`, mal 2 = 9216, für Port 0–11
- `0x03000140`, obere 16 Bits: `0x2400 = 9216`

Die letzte Stelle ist vermutlich ein Größenprofil, auf das Bit 5 der VLAN-Eigenschaften verweist. Das stützt die Vermutung oben. Ein neues VLAN ohne dieses Bit hätte womöglich eine kleinere Grenze.

Siehe auch: [Trunk-Betrieb](trunk-betrieb.md), [Firmware](firmware.md), [Konsole](konsole.md)

[Zurück zur Übersicht](../README.md)
