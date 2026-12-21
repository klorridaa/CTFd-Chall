#!/usr/bin/env python3
import base64, os, re, subprocess, tempfile, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PNG = os.path.join(HERE, '..', 'public', 'gambar.png')

# extract metadata strings
data = open(PNG,'rb').read()
# find base64 password in metadata
m = re.search(rb'backup-pass:\s*([A-Za-z0-9+/=]+)', data)
if not m:
    print('password not found in metadata'); sys.exit(1)
password = base64.b64decode(m.group(1)).decode()
print('password=', password)

tmp = tempfile.mkdtemp()
try:
    # extract appended zip
    r = subprocess.run(['unzip', '-P', password, '-o', PNG, '-d', tmp], capture_output=True, text=True)
    # flag.txt should be there
    flag_path = os.path.join(tmp, 'flag.txt')
    if not os.path.exists(flag_path):
        # maybe extracted with different name
        for root,dirs,files in os.walk(tmp):
            for fn in files:
                if 'flag' in fn:
                    flag_path = os.path.join(root,fn)
    flag = open(flag_path).read().strip()
    print(flag)
finally:
    shutil.rmtree(tmp)
