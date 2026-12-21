# Bisikan DNS Malam Hari

## Langkah
1. Buka di Wireshark, filter DNS query: `dns.flags.response == 0`.
2. Terlihat banyak query ke `sync.evil-cdn.net` dengan label seperti `00-...`, `01-...`.
3. Ekstrak dan urutkan berdasarkan indeks:
   ['3c363b3d213e', '346f0569223c', '6b3605226a28', '0539326e3431', '693e056f6232', '696b27']
4. Gabungkan hex: `3c363b3d213e346f0569223c6b3605226a280539326e3431693e056f6232696b27`
5. Decode hex lalu brute-force XOR single-byte (256 kemungkinan).
6. Dengan key 0x5a didapat flag: `flag{dn5_3xf1l_x0r_ch4nk3d_58h31}`
