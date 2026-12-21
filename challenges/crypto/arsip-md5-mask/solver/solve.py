#!/usr/bin/env python3
import os, subprocess, sys, hashlib, tempfile, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, '..', 'public')
HASH_FILE = os.path.join(PUB, 'hash.txt')
ARCHIVE = os.path.join(PUB, 'flag.7z')

# For local test, use known password from meta if present
meta_path = os.path.join(HERE, '..', 'meta.json')
if os.path.exists(meta_path):
    import json
    meta = json.load(open(meta_path))
    password = meta['password']
    # verify hash
    h = hashlib.md5(password.encode()).hexdigest().strip()
    want = open(HASH_FILE).read().strip()
    assert h == want, (h, want)
    tmp = tempfile.mkdtemp()
    try:
        r = subprocess.run(['7z', 'x', '-y', f'-p{password}', '-o' + tmp, ARCHIVE], capture_output=True, text=True)
        assert r.returncode == 0, r.stderr
        flag = open(os.path.join(tmp,'flag.txt')).read().strip()
        print(flag)
    finally:
        shutil.rmtree(tmp)
else:
    print('meta.json not found; run hashcat manually as per challenge description')
    sys.exit(1)
