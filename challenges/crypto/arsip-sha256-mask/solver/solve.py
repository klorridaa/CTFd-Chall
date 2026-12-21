#!/usr/bin/env python3
import os, subprocess, sys, hashlib, tempfile, shutil, json, itertools, string

HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, '..', 'public')
HASH_FILE = os.path.join(PUB, 'hash.txt')
ARCHIVE = os.path.join(PUB, 'flag.7z')
meta_path = os.path.join(HERE, '..', 'meta.json')

target = open(HASH_FILE).read().strip()

password = None
if os.path.exists(meta_path):
    meta = json.load(open(meta_path))
    password = meta['password']
    assert hashlib.sha256(password.encode()).hexdigest() == target

if not password:
    # brute force mask prefix + 6 chars [a-z0-9]
    # read prefix from description? not available; try hashcat
    print('No meta.json and brute force not implemented for this size'); sys.exit(1)

tmp = tempfile.mkdtemp()
try:
    r = subprocess.run(['7z','x','-y',f'-p{password}','-o'+tmp,ARCHIVE], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    print(open(os.path.join(tmp,'flag.txt')).read().strip())
finally:
    shutil.rmtree(tmp)
