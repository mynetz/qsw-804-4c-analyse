#!/usr/bin/env python3
"""Extract the files contained in a QSW-804-4C flash image.

Usage: python3 qsw_extract.py FLASH_IMAGE OUTPUT_DIR
FLASH_IMAGE is created with qsw_flash_dump.py. Works offline and does not
access the switch. The extracted files belong to QNAP/Marvell: do not publish.
"""
import re
import struct
import sys
from pathlib import Path

HEADER, ENTRY = 0x5C, 0x30


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    data, out = Path(sys.argv[1]).read_bytes(), Path(sys.argv[2])
    base = data.find(b"init\x00\x5c\x00\x01")
    if base < 0:
        sys.exit("no firmware image header found")
    count = struct.unpack_from(">I", data, base + 0x58)[0]
    if not 0 < count <= 64:
        sys.exit(f"implausible number of files: {count}")
    out.mkdir(parents=True)
    used = {}
    for i in range(count):
        e = base + HEADER + i * ENTRY
        size = struct.unpack_from(">I", data, e + 8)[0]
        name = data[e + 12:e + 28].split(b"\0")[0].decode("ascii")
        kind = struct.unpack_from(">I", data, e + 28)[0]
        start = base + struct.unpack_from(">I", data, e + 40)[0]
        if not re.fullmatch(r"\w+", name) or start + size > len(data):
            sys.exit(f"implausible entry {i}: {name!r}")
        used[name] = used.get(name, 0) + 1
        target = name if used[name] == 1 else f"{name}_{used[name]}"
        (out / target).write_bytes(data[start:start + size])
        print(f"{target:16} type {kind}  {size:7} bytes")


if __name__ == "__main__":
    main()
