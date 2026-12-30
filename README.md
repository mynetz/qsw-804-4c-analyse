# QNAP QSW-804-4C: Was steckt in diesem Switch?

**Was ist das für ein Gerät?** Der QSW-804-4C ist ein Netzwerk-[Switch](docs/glossar.md#switch): ein Verteiler, der Computer und andere Geräte per Kabel verbindet. Er ist schnell (bis 10 Gigabit pro Sekunde), hat aber keine Bedienoberfläche. Man steckt Kabel ein, mehr ist nicht vorgesehen.

**Was ist daran interessant?** Verkauft wird er als einfacher Switch. Laut Aufdruck enthält er aber einen Chip, der auch in [verwalteten Switches](docs/glossar.md#verwalteter-switch) eingesetzt wird, also in Geräten mit vielen Einstellmöglichkeiten. Über einen Wartungsanschluss im Inneren lässt sich dem Gerät beim Arbeiten zusehen.

**Was soll er können?** Vor allem eines: mehrere getrennte Netze über dasselbe Kabel weiterreichen, ohne sie zu vermischen. Die Technik dafür heißt [VLAN](docs/glossar.md#vlan).

**Was ist bekannt, was ist offen?**

- Bekannt sind die wichtigsten Bausteine, der Startablauf und viele Werkseinstellungen.
- Offen ist die wichtigste Frage: ob der Switch VLAN-Markierungen schon ab Werk unverändert weitergibt. Das wird als Nächstes gemessen.
- Offen ist auch, was der Chip in diesem Gerät darüber hinaus leisten kann.

**Was bringt das, und welche Risiken gibt es?** Im besten Fall lässt sich der Switch ohne jeden Eingriff in einem Netz mit VLANs nutzen. Müssten Einstellungen geändert werden, wären sie nach dem Ausschalten vermutlich wieder weg und müssten nach jedem Start neu gesetzt werden. Bis dahin wären die Netze nicht getrennt. Falsche Eingriffe könnten das Gerät stören oder beschädigen. Bisher wurde deshalb **nur gelesen und nichts verändert**.

## Stand

30.12.2026: Bisherige Befunde aus der früheren Analyse übernommen. Messung der VLAN-Weitergabe steht aus.

## Inhalt

### Nutzung

- [Betrieb als Trunk-Switch](docs/trunk-betrieb.md): Hauptziel, Entscheidungsweg, Regeln
- [VLAN-Register](docs/vlan.md): was über die internen Einstellungen bekannt ist
- [Fähigkeiten](docs/faehigkeiten.md): was der Chip kann und was das Gerät kann
- [Konsole](docs/konsole.md): Zugang und geprüfte Befehle

### Technik

- [Hardware-Übersicht](docs/hardware.md)
- [Switch-Chip 98DX8312](docs/chips/98dx8312.md)
- [Kupfer-PHY 88X3340](docs/chips/88x3340p.md)
- [Mikrocontroller](docs/chips/mcu.md)
- [Logikbaustein LCMXO2](docs/chips/lcmxo2.md)
- [Platine](docs/platine.md)
- [Steckplatz LAN_BOARD](docs/pcie-lan-board.md)
- [Ports](docs/ports.md)
- [Firmware](docs/firmware.md): Start, Flash-Aufteilung, Konfigurationsdateien

### Nachschlagen

- [Offene Fragen](docs/offene-fragen.md)
- [Glossar](docs/glossar.md)
- [Quellen](docs/quellen.md)
- [Protokoll](docs/protokoll.md)

Rohdaten liegen unter `rohdaten/`, Skripte unter `werkzeuge/`.
