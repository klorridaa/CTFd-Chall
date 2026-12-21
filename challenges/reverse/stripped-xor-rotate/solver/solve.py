#!/usr/bin/env python3
import os, json
HERE=os.path.dirname(os.path.abspath(__file__))
m=json.load(open(os.path.join(HERE,'..','meta.json')))
enc=m['enc']; k1=m['key1']; k2=m['key2']
def rotr8(v,n):
    v&=0xff
    return ((v>>n)|(v<<(8-n)))&0xff
# enc[i] = rotl8(b ^ k1, 3) ^ k2
# b = rotr8(enc[i]^k2, 3) ^ k1
out=[]
for x in enc:
    out.append(rotr8(x ^ k2, 3) ^ k1)
flag=bytes(out).decode()
print(flag)
