#!/usr/bin/env python3
import json,os
HERE=os.path.dirname(os.path.abspath(__file__))
m=json.load(open(os.path.join(HERE,'..','meta.json')))
key=m['key']; addc=m['addc']; expected=m['expected']
# expected[i] = ((flag[i] ^ key) + addc) & 0xff
flag = bytes([((e - addc) & 0xff) ^ key for e in expected]).decode()
print(flag)
