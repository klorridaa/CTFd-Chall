# Unduhan yang Terpecah

1. Temukan kredensial FTP di stream (USER/PASS) -> password: `N3tR4ng3_k2smcc`
2. Filter respons HTTP `206 Partial Content` untuk `/backup/archive.zip`.
3. Ambil setiap body sesuai `Content-Range: bytes start-end/total`.
4. Gabungkan berdasarkan offset start.
5. Unzip dengan password FTP.
6. Flag: flag{http_r4ng3_f7p_p4ssw0rd_pqu2}
