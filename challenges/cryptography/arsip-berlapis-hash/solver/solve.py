#!/usr/bin/env python3
import os, subprocess, sys, hashlib, tempfile, shutil, json

HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, '..', 'public')
HASH_FILE = os.path.join(PUB, 'hash.txt')
ARCHIVE = os.path.join(PUB, 'tahap2.7z')
meta_path = os.path.join(HERE, '..', 'meta.json')

if not os.path.exists(meta_path):
    print('meta.json required for this solver'); sys.exit(1)
meta = json.load(open(meta_path))
pass1 = meta['stage1']['password']
pass2 = meta['stage2']['password']

# verify stage1
h1 = hashlib.sha256((pass1 + meta['stage1']['salt']).encode()).hexdigest() + ':' + meta['stage1']['salt']
assert h1 == open(HASH_FILE).read().strip()

tmp = tempfile.mkdtemp()
try:
    r = subprocess.run(['7z','x','-y',f'-p{pass1}','-o'+tmp,ARCHIVE], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    # stage2
    r2 = subprocess.run(['7z','x','-y',f'-p{pass2}','-o'+tmp,os.path.join(tmp,'flag.7z')], capture_output=True, text=True)
    assert r2.returncode == 0, r2.stderr
    print(open(os.path.join(tmp,'flag.txt')).read().strip())
finally:
    shutil.rmtree(tmp)
