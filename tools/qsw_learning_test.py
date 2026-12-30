#!/usr/bin/env python3
"""Find out whether the switch learns MAC addresses per VLAN or shared.

Usage: qsw_learning_test.py IF_A IF_B
A random, locally administered MAC X is announced on IF_A in one VLAN. Then
IF_A sends a frame TO X. A switch that has learned X on that port drops the
frame (it would go back where it came from); otherwise it floods it to IF_B.
"""
import os
import struct
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import qsw_vlan_test as q  # noqa: E402

if len(sys.argv) != 3:
    sys.exit(__doc__)
for i in sys.argv[1:]:
    q.check(i)
socks = {i: q.open_sock(i) for i in sys.argv[1:]}


def send(sock, dst, src, vid):
    tok = b"QSWLEARN" + os.urandom(12)
    tag = b"" if vid is None else struct.pack("!HH", q.ETH_VLAN, vid)
    sock.send(dst + src + tag + struct.pack("!H", q.ETH_TEST) + tok.ljust(100, b"\0"))
    return tok


def case(a, b, learn, probe):
    res = []
    for _ in range(5):
        x, y = (b"\x02" + os.urandom(5) for _ in range(2))
        if learn != "none":
            tok = send(a, q.BCAST, x, learn)
            if not q.receive(b, tok, 0.2):
                res.append("announcement lost")
                continue
        time.sleep(0.05)
        res.append("flooded" if q.receive(b, send(a, x, y, probe), 0.2) else "filtered")
    return ", ".join(f"{r} {res.count(r)}/5" for r in sorted(set(res)))


name = lambda v: "untagged" if v is None else v if v == "none" else f"VLAN {v}"
for a, b in (sys.argv[1:], sys.argv[:0:-1]):
    print(f"{a} (other side: {b})")
    for learn, probe in (("none", None), ("none", 10), (None, None), (10, 10), (1, 1), (10, 20),
                         (20, 10), (None, 10), (10, None), (None, 1), (1, None)):
        print(f"  announced {name(learn):9} probed {name(probe):9} {case(socks[a], socks[b], learn, probe)}")
