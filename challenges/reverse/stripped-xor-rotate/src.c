
#include <stdio.h>
#include <string.h>
#include <stdint.h>

static unsigned char enc[] = {251,171,195,243,19,11,73,91,50,91,73,107,105,107,81,50,91,81,123,81,91,83,81,50,9,121,75,75,35};
static const unsigned int enc_len = 29;

static uint8_t rotl8(uint8_t v, int n){ return (uint8_t)((v<<n) | (v>>(8-n))); }

int main(void){
    char buf[128];
    printf("Masukkan password: ");
    fflush(stdout);
    if(!fgets(buf, sizeof(buf), stdin)) return 1;
    size_t n = strlen(buf);
    while(n>0 && (buf[n-1]=='\n' || buf[n-1]=='\r')) buf[--n]=0;
    if(n != enc_len){
        puts("Salah.");
        return 1;
    }
    for(size_t i=0;i<enc_len;i++){
        uint8_t v = rotl8(((uint8_t)buf[i]) ^ 0x5c, 3) ^ 0x2a;
        if(v != enc[i]){
            puts("Salah.");
            return 1;
        }
    }
    puts("Benar! Ini flag kamu:");
    puts(buf);
    return 0;
}
