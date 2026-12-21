#!/usr/bin/env python3
import os, re, sys, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, '..', 'public', 'access.log')

# boolean-based blind sqli: true responses are 200 with size 8932
# pattern: SUBSTRING((SELECT token FROM config LIMIT 1),POS,1)='CHAR'
pat = re.compile(r"SUBSTRING\(\(SELECT token FROM config LIMIT 1\),(\d+),1\)='([^']+)'", re.IGNORECASE)

found = {}
for line in open(LOG, errors='ignore'):
    m = pat.search(urllib.parse.unquote(line))
    if not m:
        continue
    pos = int(m.group(1))
    ch = m.group(2)
    tail = line.split('"')[2].strip().split()
    if len(tail) >= 2:
        status, size = tail[0], tail[1]
        if status == '200' and size == '8932':
            found[pos] = ch

if not found:
    print('not found')
    sys.exit(1)
flag = ''.join(found[i] for i in sorted(found))
print(flag)
