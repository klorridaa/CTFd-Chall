#!/usr/bin/env python3
import os, re, sys, tempfile, subprocess
from scapy.all import rdpcap, TCP, Raw

HERE=os.path.dirname(os.path.abspath(__file__))
PCAP=os.path.join(HERE,'..','public','http.pcapng')
pkts=rdpcap(PCAP)

# find FTP password
ftp_pass=None
for p in pkts:
    if p.haslayer(TCP) and p.haslayer(Raw):
        payload = bytes(p[Raw].load)
        if payload.startswith(b'PASS '):
            ftp_pass = payload.strip().split(b' ',1)[1].decode(errors='ignore')
            break
if not ftp_pass:
    print('ftp password not found'); sys.exit(1)

# collect HTTP 206 responses
# assemble TCP streams by (src,sport,dst,dport)
streams={}
for p in pkts:
    if p.haslayer(TCP) and p.haslayer(Raw) and p[TCP].sport == 80:
        key=(p['IP'].src,p[TCP].sport,p['IP'].dst,p[TCP].dport)
        streams.setdefault(key,b'')
        streams[key]+=bytes(p[Raw].load)

chunks={}
total=None
for key,data in streams.items():
    if b'206 Partial Content' not in data:
        continue
    # split header/body
    sep=b'\r\n\r\n'
    if sep not in data: continue
    hdr, body = data.split(sep,1)
    m=re.search(br'Content-Range: bytes (\d+)-(\d+)/(\d+)', hdr)
    if not m: continue
    start=int(m.group(1)); end=int(m.group(2)); total=int(m.group(3))
    m2=re.search(br'Content-Length: (\d+)', hdr)
    if m2:
        blen=int(m2.group(1))
        body=body[:blen]
    chunks[start]=body

if not chunks:
    print('no chunks'); sys.exit(1)
data=b''.join(chunks[k] for k in sorted(chunks))
if total and len(data) != total:
    # still try
    pass

tmp=tempfile.mkdtemp()
zip_path=os.path.join(tmp,'a.zip')
open(zip_path,'wb').write(data)
r=subprocess.run(['unzip','-P',ftp_pass,'-o',zip_path,'-d',tmp], capture_output=True, text=True)
flag_path=os.path.join(tmp,'flag.txt')
if os.path.exists(flag_path):
    print(open(flag_path).read().strip())
else:
    # try 7z
    r2=subprocess.run(['7z','x','-y',f'-p{ftp_pass}',f'-o{tmp}',zip_path],capture_output=True,text=True)
    if os.path.exists(flag_path):
        print(open(flag_path).read().strip())
    else:
        print('extract failed', r.stderr, r2.stderr)
        sys.exit(1)
