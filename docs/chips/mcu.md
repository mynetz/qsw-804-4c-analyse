# Mikrocontroller

**Kurz gesagt:** Neben dem Switch-Chip gibt es offenbar einen zweiten kleinen Rechner mit eigenen Wartungsanschlüssen. Typ und Aufgabe sind unbekannt.

| Beobachtung | Deutung | Status |
|---|---|---|
| Anschluss `MCU_DEBUG_CONSOLE` | eigene Debug-Konsole | Beschriftung bestätigt (Sichtprüfung), Funktion vermutet |
| Anschluss `MCU_ISP` | Programmieranschluss | Beschriftung bestätigt (Sichtprüfung), Funktion vermutet |
| Aufgabe | Lüfter, LEDs, Überwachung oder Einschaltfolge | vermutet |

**Vorsicht:** `MCU_ISP` nicht anschließen, ein Programmiergerät könnte den Baustein löschen. `MCU_DEBUG_CONSOLE` nur mit Zustimmung, zunächst nur mithörend, nach Messung des Pegels und ohne VCC.

Siehe auch: [Platine](../platine.md)

[Zurück zur Übersicht](../../README.md)
