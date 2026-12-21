# Ping yang Terlalu Banyak

- Filter ICMP echo request ke host mencurigakan (bukan 8.8.8.8), id 0x1337.
- Urutkan berdasarkan ICMP sequence number.
- Ambil 4 byte pertama tiap payload (chunk data).
- XOR single-byte brute force (256). Key = 0x5c.
- Flag: flag{1cmp_tunn3l_x0r_s3q_s0rt_q2fh}
