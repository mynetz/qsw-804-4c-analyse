#!/usr/bin/env python3
"""Send read-only commands to the QSW-804-4C console and save the raw output.

Usage: python3 qsw_read.py OUTPUT_FILE COMMAND [COMMAND ...]
Commands outside the allow-list are refused before the port is opened.
Stops at the first command that does not return to the prompt.
"""
import re
import sys
import termios
import time

import serial

ALLOWED = [re.compile(p) for p in (
    r"show version", r"show interfaces status (all|ethernet 0/\d{1,2})",
    r"config list", r"heap", r"mib-cnt \d{1,2}",
    r"md 0xb[01][0-9a-f]{6} \d{1,6}",
    r"reg r 0x[0-9a-f]{8}",
    r"xsmireg r 0 \d{1,2} \d{1,2} (0x[0-9a-f]{1,4}|\d)",
)]


def read_prompt(port, timeout):
    data, last = b"", time.monotonic()
    while time.monotonic() - last < timeout:
        chunk = port.read(4096)
        if chunk:
            data += chunk
            last = time.monotonic()
        elif re.search(rb"[\r\n]> $", data):
            return data, True
    return data, False


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    out, commands = sys.argv[1], sys.argv[2:]
    for c in commands:
        if not any(p.fullmatch(c) for p in ALLOWED):
            sys.exit(f"refused, not on the read-only list: {c}")
    with serial.Serial("/dev/ttyUSB0", 115200, timeout=0.2, exclusive=True) as port, open(out, "xb") as f:
        attr = termios.tcgetattr(port.fd)
        attr[2] &= ~termios.HUPCL
        termios.tcsetattr(port.fd, termios.TCSANOW, attr)
        for c in [""] + commands:
            port.write(c.encode() + b"\r")
            data, ok = read_prompt(port, 5)
            f.write(data)
            f.flush()
            sys.stdout.write(data.decode("latin-1").replace("\r", ""))
            if not ok:
                sys.exit(f"\nSTOP: no prompt after {c!r}")
    print()


if __name__ == "__main__":
    main()
