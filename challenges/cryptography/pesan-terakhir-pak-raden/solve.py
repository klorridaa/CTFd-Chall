import sys, re
text = open(sys.argv[1]).read()
m = re.search(r'\b[A-Za-z0-9]+\{[^}]+\}', text)
if not m:
    print('NOT FOUND'); sys.exit(1)
ct = m.group(0)
shift = 3
out = ''.join(chr((ord(c) - 97 - shift) % 26 + 97) if 'a' <= c <= 'z' else c for c in ct)
mm = re.search(r'[A-Za-z]+\{[^}]+\}', out)
print(mm.group(0) if mm else 'NOT FOUND')
