#!/usr/bin/env python3
# Send a Wake-on-LAN magic packet.
# Usage: python3 wake.py aa:bb:cc:dd:ee:ff   (MAC address of the target)
# Sender and target must share the same layer-2 network.
import socket, sys

mac = bytes.fromhex(sys.argv[1].replace(":", ""))
# Magic packet: 6 x 0xFF, then the MAC address 16 times
packet = b"\xff" * 6 + mac * 16
with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
    # UDP broadcast to port 9, sent three times in case one is lost
    for _ in range(3):
        s.sendto(packet, ("255.255.255.255", 9))
