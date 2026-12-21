# Rantai Insiden

1. Identifikasi port scan SYN dari attacker 10.0.5.77 ke victim 10.0.5.20.
2. Lihat HTTP POST exploit ke `/cgi-bin/status.cgi` (command injection, reverse shell).
3. Follow TCP stream port 4444 (reverse shell): terlihat perintah `cat /opt/backup/.sync_key` -> kunci `k3yR3v!`.
4. Ekstrak query DNS ke `cdn-sync-assets.com`, susun berdasarkan indeks.
5. Hex-decode lalu XOR dengan kunci `k3yR3v!`.
6. Flag: flag{1nc1d3nt_ch41n_dns_3xf1l_5jxt}
