#!/usr/bin/env python3
"""Check byte for byte whether frames cross the switch unchanged.

Usage: qsw_exact_test.py IF_A IF_B
Covers VLAN IDs 1-4094, priorities 0-7, priority tag (VID 0), double tags,
full-size frames and reserved multicast addresses. Changes nothing.
"""
import os
import socket
import struct
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import qsw_vlan_test as q  # noqa: E402


def receive(sock, wanted, wait):
    """Return {token: set of complete frames} for the wanted tokens."""
    got, end = {}, time.monotonic() + wait
    while (rest := end - time.monotonic()) > 0:
        sock.settimeout(rest)
        try:
            data, anc, _, addr = sock.recvmsg(65535, 256)
        except socket.timeout:
            break
        i = data.find(b"QSWEXACT")
        if addr[2] == q.PACKET_OUTGOING or i < 0 or data[i:i + 20] not in wanted:
            continue
        for lv, kind, val in anc:
            if lv == q.SOL_PACKET and kind == q.PACKET_AUXDATA and len(val) >= 20:
                if struct.unpack_from("I", val)[0] & q.TP_STATUS_VLAN_VALID:
                    tci, tpid = struct.unpack_from("HH", val, 16)
                    data = data[:12] + struct.pack("!HH", tpid or q.ETH_VLAN, tci) + data[12:]
        got.setdefault(data[i:i + 20] if data[i:i + 20] in wanted else data[i + 4:i + 24], set()).add(data)
        if len(got) == len(wanted):
            end = min(end, time.monotonic() + 0.05)
    return got


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    ifs = sys.argv[1:]
    for i in ifs:
        q.check(i)
    s = {i: q.open_sock(i) for i in ifs}
    m = {i: bytes.fromhex(q.sysfs(i, "address").replace(":", "")) for i in ifs}
    t = lambda tci, tpid=0x8100: struct.pack("!HH", tpid, tci)
    for a, b in (ifs, ifs[::-1]):
        def batch(name, cases, show_each=False):
            ok, missing, changed = 0, [], []
            for k in range(0, len(cases), 32):
                sent = {}
                for label, dst, tag, size in cases[k:k + 32]:
                    tok = b"QSWEXACT" + os.urandom(12)
                    f = dst + m[a] + tag + struct.pack("!H", q.ETH_TEST) + tok.ljust(size, b"\xa5")
                    sent[tok] = (label, f)
                    s[a].send(f)
                got = receive(s[b], sent, 0.5)
                for tok, (label, f) in sent.items():
                    r = got.get(tok)
                    if not r:
                        missing.append(label)
                    elif r == {f}:
                        ok += 1
                    else:
                        changed.append((label, [x[12:24].hex() for x in r]))
            print(f"  {name:24} identical {ok}/{len(cases)}", end="")
            print(f"  missing {missing[:10]}" if missing else "", f"  changed {changed[:5]}" if changed else "")

        print(f"{a} -> {b}")
        batch("VLAN 1-4094 broadcast", [(v, q.BCAST, t(v), 100) for v in range(1, 4095)])
        batch("VLAN 1-4094 unicast", [(v, m[b], t(v), 100) for v in range(1, 4095)])
        batch("VLAN 10, priority 0-7", [(p, m[b], t(p << 13 | 10), 100) for p in range(8)])
        batch("VLAN 0 (priority tag)", [(p, m[b], t(p << 13), 100) for p in range(8)])
        batch("double tag 8100/8100", [(1, m[b], t(100) + t(10), 100)])
        batch("double tag 88a8/8100", [(1, m[b], t(100, 0x88A8) + t(10), 100)])
        batch("1500 bytes untagged", [(1, m[b], b"", 1500)] * 10)
        batch("1500 bytes, VLAN 10", [(1, m[b], t(10), 1500)] * 10)
        for name, last in (("STP", 0), ("pause/MAC control", 1), ("LACP", 2), ("802.1X", 3), ("LLDP", 14)):
            if last == 1:
                continue  # flow-control address, deliberately not sent
            batch(f"{name} address", [(1, bytes.fromhex("0180c20000") + bytes([last]), b"", 100)])


if __name__ == "__main__":
    main()
