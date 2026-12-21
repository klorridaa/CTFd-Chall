# Arsip Rahasia Admin

## Ringkasan
Hash MD5 diberikan beserta pola password (prefix diketahui + 5 char `?l?d`). Crack dengan hashcat mask, lalu buka 7z.

## Langkah
1. Lihat `hash.txt`: `f5d3064cd1faf1f73e06d06a6c584453`
2. Pola: `Kj0_` + 5 karakter `[a-z0-9]` -> mask `Kj0_?l?d?l?d?l?d?l?d?l?d` (atau set custom charset).
3. Jalankan:
   ```bash
   hashcat -m 0 -a 3 hash.txt 'Kj0_?1?1?1?1?1' -1 '?l?d'
   ```
4. Password ditemukan: `Kj0_4kvx4`
5. Ekstrak: `7z x -p'Kj0_4kvx4' flag.7z`
6. Flag: `flag{m4sk_md5_1of904_4rc}`

## Catatan
Ruang kunci: 36^5 = 60.466.176, sangat cepat untuk MD5.
