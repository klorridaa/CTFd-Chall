# Ketikannya Terekam

1. Filter USB interrupt IN dari device keyboard (endpoint 0x81, device 3).
2. Parse USBPcap header (27 byte) lalu ambil HID report 8 byte.
3. Byte 0 = modifier (Shift), byte 2 = keycode.
4. Rekonstruksi ketikan, terapkan Shift dan Backspace.
5. Flag: flag{usb_h1d_k3yb04rd_c4ptur3_pp4x}
