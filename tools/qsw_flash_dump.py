#!/usr/bin/env python3
"""Read a flash range of the QSW-804-4C with 'md' and save it as a binary file.

Usage: python3 qsw_flash_dump.py START LENGTH OUTPUT   (hex or decimal)
Read only. Every block is checked for completeness and repeated up to three
times. Stops if the prompt does not return. Resumes an unfinished OUTPUT.part.
"""
import hashlib
import os
import re
import sys
import termios
import time

import serial

from qsw_read import read_prompt

BLOCK = 0x10000
LINE = re.compile(rb"^0x([0-9a-f]{8}):((?:\s+[0-9a-f]{8})+)\s*$", re.I)


def parse(raw, start, size):
    mem = {}
    for line in re.split(rb"[\r\n]+", raw):
        m = LINE.match(line)
        if m:
            addr = int(m[1], 16)
            for w in m[2].split():
                mem[addr] = int(w, 16).to_bytes(4, "little")
                addr += 4
    want = range(start, start + size, 4)
    if len(mem) != len(want) or any(a not in mem for a in want):
        return None
    return b"".join(mem[a] for a in want)


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    start, length, out = int(sys.argv[1], 0), int(sys.argv[2], 0), sys.argv[3]
    if start % 4 or length % BLOCK or start < 0xB0000000 or start + length > 0xB2000000:
        sys.exit("range must be 64 KB blocks inside the 32 MB flash window")
    if os.path.exists(out):
        sys.exit(f"{out} already exists")
    part = out + ".part"
    done = os.path.getsize(part) // BLOCK * BLOCK if os.path.exists(part) else 0
    t0 = time.monotonic()
    with serial.Serial("/dev/ttyUSB0", 115200, timeout=0.2, exclusive=True) as port, open(part, "ab") as f:
        f.truncate(done)
        attr = termios.tcgetattr(port.fd)
        attr[2] &= ~termios.HUPCL
        termios.tcsetattr(port.fd, termios.TCSANOW, attr)
        port.write(b"\r")
        if not read_prompt(port, 5)[1]:
            sys.exit("STOP: no prompt")
        for addr in range(start + done, start + length, BLOCK):
            for attempt in range(1, 4):
                port.write(b"md 0x%08x %d\r" % (addr, BLOCK))
                raw, ok = read_prompt(port, 5)
                if not ok:
                    sys.exit(f"STOP: no prompt after block 0x{addr:08x}")
                data = parse(raw, addr, BLOCK)
                if data:
                    break
                print(f"0x{addr:08x}: incomplete, attempt {attempt}", flush=True)
            else:
                sys.exit(f"STOP: block 0x{addr:08x} failed three times")
            f.write(data)
            f.flush()
    os.rename(part, out)
    print(f"{out}: {length} bytes, {time.monotonic() - t0:.0f} s, "
          f"sha256 {hashlib.sha256(open(out, 'rb').read()).hexdigest()}")


if __name__ == "__main__":
    main()
