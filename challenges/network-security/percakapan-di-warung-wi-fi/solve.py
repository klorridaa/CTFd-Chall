import sys, struct, base64, re
d = open(sys.argv[1], 'rb').read()
# pcap global header 24 bytes
pos = 24; found = None
while pos + 16 <= len(d):
    ts, us, incl, orig = struct.unpack('<IIII', d[pos:pos+16]); pos += 16
    pkt = d[pos:pos+incl]; pos += incl
    if b'Authorization: Basic ' in pkt:
        tok = pkt.split(b'Authorization: Basic ', 1)[1].split(b'\r\n', 1)[0]
        dec = base64.b64decode(tok).decode()
        m = re.search(r'flag\{[^}]+\}', dec)
        if m: found = m.group(0)
print(found if found else 'NOT FOUND')
