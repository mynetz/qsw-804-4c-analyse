#!/usr/bin/env python3
"""Prueft, wie ein Switch getaggte und ungetaggte Frames weitergibt.

Beide Interfaces gehoeren zu demselben Rechner und haengen am Switch:
  sudo python3 qsw_vlan_test.py IF_A IF_B [--vlans 1,2,100,4094] [--groesse 9000]

Sendet rohe Testframes (Ethertype 0x88B5) auf Layer 2. Aendert weder
IP-Konfiguration noch Interfaces und schreibt nichts auf den Switch.
"""
import argparse
import os
import socket
import struct
import sys
import time

ETH_TEST, ETH_VLAN = 0x88B5, 0x8100
ETH_P_ALL = 3
SOL_PACKET, PACKET_ADD_MEMBERSHIP, PACKET_AUXDATA = 263, 1, 8
PACKET_MR_PROMISC, PACKET_OUTGOING = 1, 4
TP_STATUS_VLAN_VALID = 1 << 4
BCAST = b"\xff" * 6
BPDU = bytes.fromhex("0180c2000000")


def sysfs(iface, name):
    with open(f"/sys/class/net/{iface}/{name}") as f:
        return f.read().strip()


def check(iface):
    if not os.path.isdir(f"/sys/class/net/{iface}"):
        sys.exit(f"{iface}: Interface nicht gefunden")
    with open("/proc/net/route") as f:
        if any(z.split()[0] == iface and z.split()[1] == "00000000"
               for z in f.readlines()[1:] if z.strip()):
            sys.exit(f"{iface}: traegt die Default-Route. Abbruch, falsches Interface?")
    if os.path.exists("/proc/net/ipv6_route"):
        with open("/proc/net/ipv6_route") as f:
            for z in f:
                t = z.split()
                if t[-1] == iface and t[0] == "0" * 32 and t[1] == "00":
                    sys.exit(f"{iface}: traegt die IPv6-Default-Route. Abbruch.")
    if os.path.exists(f"/sys/class/net/{iface}/master"):
        sys.exit(f"{iface}: gehoert zu einer Bridge oder einem Bond. Abbruch.")
    try:
        if sysfs(iface, "carrier") != "1":
            raise OSError
    except OSError:
        sys.exit(f"{iface}: kein Link. Kabel pruefen oder 'ip link set {iface} up'")


def open_sock(iface):
    s = socket.socket(socket.AF_PACKET, socket.SOCK_RAW, socket.htons(ETH_P_ALL))
    s.bind((iface, ETH_P_ALL))
    s.setsockopt(SOL_PACKET, PACKET_ADD_MEMBERSHIP,
                 struct.pack("iHH8s", socket.if_nametoindex(iface), PACKET_MR_PROMISC, 0, b""))
    s.setsockopt(SOL_PACKET, PACKET_AUXDATA, 1)
    return s


def receive(sock, token, wait):
    """Liefert die Menge der gesehenen VLAN-IDs (None = ungetaggt)."""
    seen, end = set(), time.monotonic() + wait
    while (rest := end - time.monotonic()) > 0:
        sock.settimeout(rest)
        try:
            data, anc, _, addr = sock.recvmsg(65535, 256)
        except socket.timeout:
            break
        if addr[2] == PACKET_OUTGOING or token not in data:
            continue
        vid = None
        if data[12:14] == struct.pack("!H", ETH_VLAN):
            vid = struct.unpack("!H", data[14:16])[0] & 0xFFF
        for level, kind, val in anc:
            if level == SOL_PACKET and kind == PACKET_AUXDATA and len(val) >= 18:
                if struct.unpack_from("I", val)[0] & TP_STATUS_VLAN_VALID:
                    vid = struct.unpack_from("H", val, 16)[0] & 0xFFF
        seen.add(vid)
    return seen


def show(v):
    return "ungetaggt" if v is None else f"Tag {v}"


def verdict(sent, seen):
    if not seen:
        return "VERWORFEN (nichts angekommen)"
    if seen == {sent}:
        return "UNVERAENDERT"
    got = ", ".join(sorted(map(show, seen)))
    if sent is not None and seen == {None}:
        return "TAG ENTFERNT"
    return f"VERAENDERT, angekommen: {got}"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("if_a")
    p.add_argument("if_b")
    p.add_argument("--vlans", default="1,2,100,4094")
    p.add_argument("--groesse", type=int, default=100, help="Nutzlast in Bytes (Interface-MTU beachten)")
    p.add_argument("--warten", type=float, default=0.5, help="Sekunden je Test")
    a = p.parse_args()
    try:
        vlans = [int(v) for v in a.vlans.split(",")]
    except ValueError:
        p.error("--vlans: nur Zahlen, mit Komma getrennt")
    if any(not 1 <= v <= 4094 for v in vlans):
        p.error("--vlans: erlaubt sind 1 bis 4094")
    if a.if_a == a.if_b:
        p.error("zwei verschiedene Interfaces angeben")
    for i in (a.if_a, a.if_b):
        check(i)
        if not 46 <= a.groesse <= int(sysfs(i, "mtu")):
            p.error(f"--groesse muss zwischen 46 und der MTU von {i} liegen")
    socks = {i: open_sock(i) for i in (a.if_a, a.if_b)}
    macs = {i: bytes.fromhex(sysfs(i, "address").replace(":", "")) for i in socks}

    def probe(src, dst, target, vid):
        token = b"QSWTEST" + os.urandom(12)
        tag = b"" if vid is None else struct.pack("!HH", ETH_VLAN, vid)
        frame = target + macs[src] + tag + struct.pack("!H", ETH_TEST) + token.ljust(a.groesse, b"\0")
        for _ in range(3):
            socks[src].send(frame)
        return receive(socks[dst], token, a.warten)

    base_ok = True
    for src, dst in ((a.if_a, a.if_b), (a.if_b, a.if_a)):
        print(f"\n{src} -> {dst}")
        for vid in [None] + vlans:
            for name, target in (("Broadcast", BCAST), ("Unicast", macs[dst])):
                res = verdict(vid, probe(src, dst, target, vid))
                print(f"  {show(vid):10} {name:10} {res}")
                if vid is None and res != "UNVERAENDERT":
                    base_ok = False
        print(f"  {'ungetaggt':10} {'BPDU-Ziel':10} {verdict(None, probe(src, dst, BPDU, None))}")
    if not base_ok:
        print("\nACHTUNG: Schon ungetaggte Frames kommen nicht sauber an. "
              "Die VLAN-Ergebnisse sind so nicht aussagekraeftig.")
        sys.exit(1)


if __name__ == "__main__":
    main()
