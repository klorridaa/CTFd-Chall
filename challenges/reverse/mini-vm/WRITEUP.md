# Mesin Kecil Misterius

Interpreter VM sederhana dengan opcode:
- 0x01 LOAD_IMM reg, imm
- 0x02 LOAD_INP reg, idx
- 0x03 XOR reg, reg
- 0x04 ADD reg, imm
- 0x05 CMP_NE reg, imm (set fail)
- 0x20 PRINT_OK

Untuk tiap indeks: input[i] XOR 0x37, lalu + 0x13, dibandingkan dengan konstanta.
Inverse: `chr(((expected - addc) & 0xff) ^ key)`

Flag: flag{m1n1_vm_byt3c0d3_r3v_pbj1}
