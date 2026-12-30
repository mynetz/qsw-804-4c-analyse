#!/usr/bin/env python3
"""Dekodiert md-Dumps des QNAP QSW-804-4C aus einem picocom-Log.

Aufruf: python3 qsw_md_decode.py qnap-console.log [ausgabeordner]
Liest nur das Log, greift nicht auf den Switch zu.
"""
import re
import sys
from pathlib import Path

# Name, Adresse, Groesse laut "config list" (Firmware 1.0.10)
FILES = [
    ("device_1", 0xB01403EC, 5357),
    ("device_2", 0xB01418D9, 37438),
    ("device_enable", 0xB01A6717, 34),
    ("mapping", 0xB01A6739, 11268),
    ("pizza", 0xB01A933D, 172439),
    ("led_config", 0xB01D34D4, 1760),
    ("eee_config", 0xB01D3BB4, 1070),
    ("vlan_config", 0xB01D3FE2, 5283),
    ("vlan_autoLeran", 0xB01D5485, 120),
    ("port_autoLeran", 0xB01D54FD, 3240),
    ("port_config", 0xB01D61A5, 1699),
    ("fc_qos_config", 0xB01D6848, 13422),
    ("jumbo_9216", 0xB01D9CB6, 1195),
    ("xfi_tx", 0xB01DA161, 713),
]
LINE = re.compile(r"^(?:>\s*)?0x([0-9a-fA-F]{8}):((?:\s+[0-9a-fA-F]{8})+)\s*$")


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    out = Path(sys.argv[2] if len(sys.argv) == 3 else "qsw-config")
    mem, conflicts = {}, set()
    text = Path(sys.argv[1]).read_bytes().decode("latin-1")
    for line in re.split(r"[\r\n]+", text):
        m = LINE.match(line)
        if not m:
            continue
        addr = int(m[1], 16)
        for word in m[2].split():
            for b in int(word, 16).to_bytes(4, "little"):
                if mem.get(addr, b) != b:
                    conflicts.add(addr)
                mem[addr] = b
                addr += 1
    if not mem:
        sys.exit("Keine md-Zeilen im Log gefunden.")
    out.mkdir(parents=True, exist_ok=True)
    for name, start, size in FILES:
        span = range(start, start + size)
        have = sum(a in mem for a in span)
        if not have:
            continue
        bad = sum(a in conflicts for a in span)
        if have < size:
            gap = next(a for a in span if a not in mem)
            print(f"{name:15} UNVOLLSTAENDIG {have}/{size} Bytes, erste Luecke 0x{gap:08x}")
            continue
        (out / f"{name}.txt").write_bytes(bytes(mem[a] for a in span))
        note = f"  ACHTUNG: {bad} Bytes widerspruechlich gelesen" if bad else ""
        print(f"{name:15} OK {size} Bytes{note}")


if __name__ == "__main__":
    main()
