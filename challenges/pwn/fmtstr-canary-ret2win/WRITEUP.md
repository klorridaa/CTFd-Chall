# Buku Tamu Bocor

1. Format string di `printf(name)` -> leak canary dengan `%23$p`.
2. Buffer overflow di `gets(note)` (note di rbp-0x50, canary di rbp-0x8) -> padding 72 byte + canary + saved RBP + alamat `win()` (0x40122e, no PIE).
3. `win()` membaca `flag.txt` dan mencetak flag.

Flag: flag{f0rm4t_l34k_c4n4ry_r3t2w1n_hl39}
