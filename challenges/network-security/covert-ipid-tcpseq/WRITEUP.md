# Header yang Berbisik

- Filter TCP SYN ke 172.16.40.80:443 dengan IP.ID berpola 0x7Axx.
- Index = IP.ID & 0xFF, data byte = (TCP.seq >> 24) & 0xFF.
- Susun berdasarkan index, XOR single-byte (key 0x3d).
- Flag: flag{c0v3rt_1p1d_tcp_s3q_ch4n_x89o}
