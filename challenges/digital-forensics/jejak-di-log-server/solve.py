import sys, re, base64
data = open(sys.argv[1], 'r', errors='ignore').read()
found = None
for tok in re.findall(r'[A-Za-z0-9+/]{12,}={0,2}', data):
    for i in range(len(tok)):
        sub = tok[i:]
        if len(sub) % 4:
            continue
        try:
            dec = base64.b64decode(sub).decode(errors='ignore')[::-1]
        except Exception:
            continue
        m = re.search(r'flag\{[^}]+\}', dec)
        if m:
            found = m.group(0); break
    if found: break
print(found if found else 'NOT FOUND')
