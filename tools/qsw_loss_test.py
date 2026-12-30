#!/usr/bin/env python3
"""Count lost and damaged frames between two interfaces on the same computer.

Usage: qsw_loss_test.py IF_A IF_B [--count 20000] [--vlan N] [--pcap FILE]
Sends numbered raw frames (Ethertype 0x88B5, 1400 bytes) in small bursts.
--pcap stores the first 200 received test frames, VLAN tag restored.
"""
import argparse
import os
import struct
import sys
import time
import zlib
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import qsw_vlan_test as q  # noqa: E402
import socket  # noqa: E402

MAGIC = b"QSWLOSS"


def run(tx, rx, src, dst, count, vlan, pcap):
    run_id = os.urandom(4)
    tag = b"" if vlan is None else struct.pack("!HH", q.ETH_VLAN, vlan)
    seen, dup, bad, vids = set(), 0, 0, {}

    def drain(wait):
        nonlocal dup, bad
        end = time.monotonic() + wait
        while True:
            rx.settimeout(max(end - time.monotonic(), 0.0001))
            try:
                data, anc, _, addr = rx.recvmsg(65535, 256)
            except (socket.timeout, BlockingIOError):
                return
            if addr[2] == q.PACKET_OUTGOING or MAGIC + run_id not in data:
                continue
            vid, full = None, data
            if data[12:14] == b"\x81\x00":
                vid = struct.unpack("!H", data[14:16])[0] & 0xFFF
            for lv, kind, val in anc:
                if lv == q.SOL_PACKET and kind == q.PACKET_AUXDATA and len(val) >= 18:
                    if struct.unpack_from("I", val)[0] & q.TP_STATUS_VLAN_VALID:
                        tci = struct.unpack_from("H", val, 16)[0]
                        vid = tci & 0xFFF
                        full = data[:12] + struct.pack("!HH", q.ETH_VLAN, tci) + data[12:]
            body = data[data.index(MAGIC):][:1400]
            if zlib.crc32(body[:-4]) != struct.unpack("!I", body[-4:])[0]:
                bad += 1
                continue
            n = struct.unpack("!I", body[11:15])[0]
            dup += n in seen
            seen.add(n)
            vids[vid] = vids.get(vid, 0) + 1
            if pcap and n < 200:
                t = time.time()
                pcap.write(struct.pack("<IIII", int(t), int(t % 1 * 1e6), len(full), len(full)) + full)

    for n in range(count):
        body = (MAGIC + run_id + struct.pack("!I", n)).ljust(1396, b"\x5a")
        tx.send(dst + src + tag + struct.pack("!H", q.ETH_TEST) + body + struct.pack("!I", zlib.crc32(body)))
        if n % 16 == 15:
            drain(0.001)
    drain(1)
    print(f"  sent {count}, received {len(seen)}, lost {count - len(seen)}, duplicates {dup}, "
          f"damaged {bad}, seen as { {q.show(k): v for k, v in vids.items()} }")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("if_a")
    p.add_argument("if_b")
    p.add_argument("--count", type=int, default=20000)
    p.add_argument("--vlan", type=int)
    p.add_argument("--pcap")
    a = p.parse_args()
    for i in (a.if_a, a.if_b):
        q.check(i)
    s = {i: q.open_sock(i) for i in (a.if_a, a.if_b)}
    m = {i: bytes.fromhex(q.sysfs(i, "address").replace(":", "")) for i in s}
    pcap = open(a.pcap, "xb") if a.pcap else None
    if pcap:
        pcap.write(struct.pack("<IHHiIII", 0xA1B2C3D4, 2, 4, 0, 0, 65535, 1))
    for x, y in ((a.if_a, a.if_b), (a.if_b, a.if_a)):
        print(f"{x} -> {y}, {q.show(a.vlan)}")
        run(s[x], s[y], m[x], m[y], a.count, a.vlan, pcap)


if __name__ == "__main__":
    main()
