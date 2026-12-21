import sys, re
data = open(sys.argv[1],'rb').read()
m = re.search(rb'flag\{[^}]+\}', data)
print(m.group(0).decode() if m else 'NOT FOUND')
