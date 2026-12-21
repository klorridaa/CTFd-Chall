#!/usr/bin/env python3
import os,re,sys
from scapy.all import rdpcap, TCP, Raw, DNS, DNSQR, IP

HERE=os.path.dirname(os.path.abspath(__file__))
PCAP=os.path.join(HERE,'..','public','incident.pcapng')
pkts=rdpcap(PCAP)

# 1) find key from reverse shell session (port 4444)
shell_data=b''
for p in pkts:
    if p.haslayer(TCP) and p.haslayer(Raw) and (p[TCP].sport==4444 or p[TCP].dport==4444):
        shell_data += bytes(p[Raw].load)

# look for key by finding 'cat /opt/backup/.sync_key' response
# the key is the line after that command
m=re.search(rb'cat /opt/backup/\.sync_key\n([^\n]+)\n', shell_data)
if not m:
    # fallback: find short printable token
    print('key not found in shell'); sys.exit(1)
key=m.group(1).strip()

# 2) extract DNS exfil chunks for cdn-sync-assets.com
chunks={}
for p in pkts:
    if p.haslayer(DNS) and p.haslayer(DNSQR) and p[DNS].qr==0:
        qname=p[DNSQR].qname
        if isinstance(qname,bytes): qname=qname.decode(errors='ignore').rstrip('.')
        mm=re.match(r'^(\d+)-([0-9a-f]+)\.cdn-sync-assets\.com$', qname)
        if mm:
            chunks[int(mm.group(1))]=mm.group(2)

if not chunks:
    print('no exfil chunks'); sys.exit(1)
hexdata=''.join(chunks[i] for i in sorted(chunks))
raw=bytes.fromhex(hexdata)
# xor decrypt
out=bytes([raw[i]^key[i%len(key)] for i in range(len(raw))]).decode(errors='ignore')
mm=re.search(r'flag\{[^}]+\}', out)
if mm:
    print(mm.group(0))
else:
    print(out)
