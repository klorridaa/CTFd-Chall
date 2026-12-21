# Foto Arsip Panitia

## Langkah
1. Jalankan `strings gambar.png | grep backup` atau periksa chunk PNG.
2. Ditemukan metadata: `backup-pass: UDRuMXQxYUxLU19kYjN0dnI=`
3. Decode Base64: `UDRuMXQxYUxLU19kYjN0dnI=` -> `P4n1t1aLKS_db3tvr`
4. File PNG juga berisi ZIP yang ditempel di akhir (polyglot). Ekstrak:
   `unzip -P 'P4n1t1aLKS_db3tvr' gambar.png`
5. Baca `flag.txt` -> `flag{m3t4d4t4_png_h1d3s_gsryi}`
