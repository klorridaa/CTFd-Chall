
#include <stdio.h>
#include <string.h>
#include <stdint.h>

static unsigned char prog[] = {2,0,0,1,1,55,3,0,1,4,0,19,5,0,100,2,0,1,1,1,55,3,0,1,4,0,19,5,0,110,2,0,2,1,1,55,3,0,1,4,0,19,5,0,105,2,0,3,1,1,55,3,0,1,4,0,19,5,0,99,2,0,4,1,1,55,3,0,1,4,0,19,5,0,95,2,0,5,1,1,55,3,0,1,4,0,19,5,0,109,2,0,6,1,1,55,3,0,1,4,0,19,5,0,25,2,0,7,1,1,55,3,0,1,4,0,19,5,0,108,2,0,8,1,1,55,3,0,1,4,0,19,5,0,25,2,0,9,1,1,55,3,0,1,4,0,19,5,0,123,2,0,10,1,1,55,3,0,1,4,0,19,5,0,84,2,0,11,1,1,55,3,0,1,4,0,19,5,0,109,2,0,12,1,1,55,3,0,1,4,0,19,5,0,123,2,0,13,1,1,55,3,0,1,4,0,19,5,0,104,2,0,14,1,1,55,3,0,1,4,0,19,5,0,97,2,0,15,1,1,55,3,0,1,4,0,19,5,0,86,2,0,16,1,1,55,3,0,1,4,0,19,5,0,23,2,0,17,1,1,55,3,0,1,4,0,19,5,0,103,2,0,18,1,1,55,3,0,1,4,0,19,5,0,26,2,0,19,1,1,55,3,0,1,4,0,19,5,0,102,2,0,20,1,1,55,3,0,1,4,0,19,5,0,23,2,0,21,1,1,55,3,0,1,4,0,19,5,0,123,2,0,22,1,1,55,3,0,1,4,0,19,5,0,88,2,0,23,1,1,55,3,0,1,4,0,19,5,0,23,2,0,24,1,1,55,3,0,1,4,0,19,5,0,84,2,0,25,1,1,55,3,0,1,4,0,19,5,0,123,2,0,26,1,1,55,3,0,1,4,0,19,5,0,90,2,0,27,1,1,55,3,0,1,4,0,19,5,0,104,2,0,28,1,1,55,3,0,1,4,0,19,5,0,112,2,0,29,1,1,55,3,0,1,4,0,19,5,0,25,2,0,30,1,1,55,3,0,1,4,0,19,5,0,93,32,255};
static unsigned int prog_len = 467;
static unsigned int expected_len = 31;

/* Mini VM */
int main(void){
    char buf[128];
    printf("Masukkan serial: ");
    fflush(stdout);
    if(!fgets(buf,sizeof(buf),stdin)) return 1;
    size_t n = strlen(buf);
    while(n>0 && (buf[n-1]=='\n'||buf[n-1]=='\r')) buf[--n]=0;
    if(n != expected_len){ puts("Nope."); return 1; }

    uint8_t r[4] = {0,0,0,0};
    int fail = 0;
    unsigned int ip = 0;
    while(ip < prog_len){
        uint8_t op = prog[ip++];
        switch(op){
            case 0x01: { /* LOAD_IMM reg, imm */
                uint8_t reg = prog[ip++]; uint8_t imm = prog[ip++];
                r[reg&3] = imm;
                break;
            }
            case 0x02: { /* LOAD_INP reg, idx */
                uint8_t reg = prog[ip++]; uint8_t idx = prog[ip++];
                if(idx >= n){ fail=1; r[reg&3]=0; }
                else r[reg&3] = (uint8_t)buf[idx];
                break;
            }
            case 0x03: { /* XOR reg, reg */
                uint8_t a = prog[ip++]; uint8_t b = prog[ip++];
                r[a&3] ^= r[b&3];
                break;
            }
            case 0x04: { /* ADD reg, imm */
                uint8_t a = prog[ip++]; uint8_t imm = prog[ip++];
                r[a&3] = (uint8_t)(r[a&3] + imm);
                break;
            }
            case 0x05: { /* CMP_NE reg, imm */
                uint8_t a = prog[ip++]; uint8_t imm = prog[ip++];
                if(r[a&3] != imm) fail = 1;
                break;
            }
            case 0x20:
                if(!fail){ puts("Correct!"); puts(buf); return 0; }
                puts("Nope.");
                return 1;
            case 0xFF:
                if(!fail){ puts("Correct!"); puts(buf); return 0; }
                puts("Nope.");
                return 1;
            default:
                puts("Nope.");
                return 1;
        }
    }
    puts("Nope.");
    return 1;
}
