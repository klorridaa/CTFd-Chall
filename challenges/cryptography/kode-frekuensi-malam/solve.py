import sys, re
data = open(sys.argv[1]).read().strip()
raw = bytes.fromhex(data)
key = b'radio'
pt = bytes(b ^ key[i % len(key)] for i, b in enumerate(raw)).decode()
m = re.search(r'flag\{[^}]+\}', pt)
print(m.group(0) if m else 'NOT FOUND')
