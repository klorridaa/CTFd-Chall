import sys
data = open(sys.argv[1]).read().strip()
print(bytes.fromhex(data).decode())
