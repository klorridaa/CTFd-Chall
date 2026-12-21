#!/usr/bin/env python3
import os, struct, sys

HERE=os.path.dirname(os.path.abspath(__file__))
PCAP=os.path.join(HERE,'..','public','usb.pcap')

# HID usage ID to char map
NORMAL = {
    0x04:'a',0x05:'b',0x06:'c',0x07:'d',0x08:'e',0x09:'f',0x0a:'g',0x0b:'h',0x0c:'i',0x0d:'j',
    0x0e:'k',0x0f:'l',0x10:'m',0x11:'n',0x12:'o',0x13:'p',0x14:'q',0x15:'r',0x16:'s',0x17:'t',
    0x18:'u',0x19:'v',0x1a:'w',0x1b:'x',0x1c:'y',0x1d:'z',
    0x1e:'1',0x1f:'2',0x20:'3',0x21:'4',0x22:'5',0x23:'6',0x24:'7',0x25:'8',0x26:'9',0x27:'0',
    0x28:'\n',0x2a:'\b',0x2b:'\t',0x2c:' ',0x2d:'-',0x2e:'=',0x2f:'[',0x30:']',0x31:'\\',
    0x33:';',0x34:"'",0x35:'`',0x36:',',0x37:'.',0x38:'/'
}
SHIFT = {
    'a':'A','b':'B','c':'C','d':'D','e':'E','f':'F','g':'G','h':'H','i':'I','j':'J','k':'K','l':'L','m':'M',
    'n':'N','o':'O','p':'P','q':'Q','r':'R','s':'S','t':'T','u':'U','v':'V','w':'W','x':'X','y':'Y','z':'Z',
    '1':'!','2':'@','3':'#','4':'$','5':'%','6':'^','7':'&','8':'*','9':'(','0':')',
    '-':'_','=':'+','[':'{',']':'}','\\':'|',';':':',"'":'"',',':'<','.':'>','/':'?','`':'~'
}

def parse_pcap(path):
    data=open(path,'rb').read()
    magic = struct.unpack('<I', data[:4])[0]
    if magic == 0xa1b2c3d4:
        endian='<'; off=24
    elif magic == 0xd4c3b2a1:
        endian='>'; off=24
    else:
        raise SystemExit('not pcap')
    pkts=[]
    while off+16 <= len(data):
        ts_sec,ts_usec,incl,orig = struct.unpack(endian+'IIII', data[off:off+16])
        off+=16
        pkt=data[off:off+incl]; off+=incl
        pkts.append(pkt)
    return pkts

out = []
for pkt in parse_pcap(PCAP):
    if len(pkt) < 27: continue
    hdr_len,irp_id,status,function,info,bus,device,endpoint,transfer,data_length = struct.unpack('<HQIH BHHBBI', pkt[:27])
    payload = pkt[hdr_len:hdr_len+data_length]
    # keyboard interrupt IN on device 3 endpoint 0x81, 8 bytes
    if device == 3 and endpoint == 0x81 and len(payload) == 8:
        mod = payload[0]
        keycode = payload[2]  # first key
        if keycode == 0:
            continue
        if keycode == 0x2a: # backspace
            if out: out.pop()
            continue
        ch = NORMAL.get(keycode)
        if not ch: continue
        if mod & 0x22: # left or right shift
            ch = SHIFT.get(ch, ch)
        out.append(ch)

text=''.join(out)
# print flag line
import re
m=re.search(r'flag\{[^}]+\}', text)
if m:
    print(m.group(0))
else:
    print(text)
