#!/usr/bin/env python3
import os, sys
from scapy.all import rdpcap, ICMP, IP, Raw

HERE=os.path.dirname(os.path.abspath(__file__))
PCAP=os.path.join(HERE,'..','public','icmp.pcapng')
pkts=rdpcap(PCAP)

# collect suspicious ICMP echo requests (type 8) to the exfil dst
# heuristic: find dst with unusual ICMP id or just group by (id,dst)
groups={}
for p in pkts:
    if p.haslayer(ICMP) and p.haslayer(IP) and p[ICMP].type==8 and p.haslayer(Raw):
        key=(p[IP].dst, p[ICMP].id)
        groups.setdefault(key, []).append(p)

# pick the group that is not common ping (8.8.8.8) and has small count but sequential seq
candidates=[]
for (dst,icmp_id), items in groups.items():
    if dst == '8.8.8.8': continue
    seqs=sorted(set(p[ICMP].seq for p in items))
    candidates.append((len(items), dst, icmp_id, items))
candidates.sort()
# the exfil one is the small one with fixed id to unusual dst
target=None
for cnt,dst,icmp_id,items in candidates:
    if dst != '8.8.8.8' and cnt < 50:
        target=items
        break
if not target:
    print('not found'); sys.exit(1)

# sort by seq
target.sort(key=lambda p: p[ICMP].seq)
raw=b''.join(bytes(p[Raw].load)[:4] for p in target)  # 4 bytes per chunk

# brute xor single byte
for k in range(256):
    out=bytes([b^k for b in raw])
    try:
        s=out.decode()
    except:
        continue
    if 'flag{' in s:
        # trim to flag
        import re
        m=re.search(r'flag\{[^}]+\}', s)
        if m:
            print(m.group(0)); sys.exit(0)
print('not found'); sys.exit(1)
