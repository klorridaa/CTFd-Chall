#!/usr/bin/env python3
import os, re, sys
from scapy.all import rdpcap, DNS, DNSQR

HERE = os.path.dirname(os.path.abspath(__file__))
PCAP = os.path.join(HERE, '..', 'public', 'traffic.pcap')

pkts = rdpcap(PCAP)
chunks = {}
for p in pkts:
    if p.haslayer(DNS) and p.haslayer(DNSQR) and p[DNS].qr == 0:
        qname = p[DNSQR].qname
        if isinstance(qname, bytes):
            qname = qname.decode(errors='ignore').rstrip('.')
        # look for pattern NN-hex.sync.evil-cdn.net
        m = re.match(r'^(\d+)-([0-9a-f]+)\.sync\.evil-cdn\.net$', qname)
        if m:
            chunks[int(m.group(1))] = m.group(2)

if not chunks:
    print('no chunks found'); sys.exit(1)

data = ''.join(chunks[i] for i in sorted(chunks))
raw = bytes.fromhex(data)

# brute force single-byte xor
for k in range(256):
    try:
        out = bytes([b ^ k for b in raw]).decode()
    except:
        continue
    if out.startswith('flag{') and out.endswith('}'):
        print(out)
        sys.exit(0)

print('not found')
sys.exit(1)
