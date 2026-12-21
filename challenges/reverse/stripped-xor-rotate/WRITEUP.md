# Password Berputar

Binary stripped. Di decompiler terlihat loop yang membandingkan tiap byte input setelah transformasi:
- `v = rotl8((input[i] ^ 0x5c), 3) ^ 0x2a`
- dibandingkan dengan array konstanta.

Inverse:
- `b = rotr8(enc[i] ^ 0x2a, 3) ^ 0x5c`

Jalankan solver -> flag{x0r_r0t4t3_r3v3rs3_86pp}
