#!/usr/bin/env python3
import os, re, sys
from scapy.all import rdpcap, IP, TCP

HERE=os.path.dirname(os.path.abspath(__file__))
PCAP=os.path.join(HERE,'..','public','covert.pcapng')
pkts=rdpcap(PCAP)

# find TCP SYN packets to dst 172.16.40.80:443 with IP.ID prefix 0x7A00
items={}
for p in pkts:
    if p.haslayer(IP) and p.haslayer(TCP):
        ip=p[IP]; tcp=p[TCP]
        if tcp.flags & 0x02 and not (tcp.flags & 0x10): # SYN
            if (ip.id & 0xFF00) == 0x7A00:
                idx = ip.id & 0xFF
                data_byte = (tcp.seq >> 24) & 0xFF
                items[idx]=data_byte

if not items:
    print('not found'); sys.exit(1)
raw=bytes(items[i] for i in sorted(items))
# brute xor
for k in range(256):
    out=bytes([b^k for b in raw])
    try:
        s=out.decode()
    except:
        continue
    m=re.search(r'flag\{[^}]+\}', s)
    if m:
        print(m.group(0)); sys.exit(0)
print('not found'); sys.exit(1)
