#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

void setup(void) {
    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);
}

void win(void) {
    char buf[128];
    FILE *f = fopen("flag.txt", "r");
    if (!f) {
        puts("flag.txt missing. Hubungi admin.");
        exit(1);
    }
    if (fgets(buf, sizeof(buf), f) == NULL) {
        puts("Gagal membaca flag.");
        exit(1);
    }
    printf("Selamat! Ini flag kamu: %s", buf);
    fclose(f);
}

void vuln(void) {
    char name[64];
    char note[64];

    puts("=== Buku Tamu Digital ===");
    printf("Nama: ");
    if (fgets(name, sizeof(name), stdin) == NULL) return;
    printf("Halo, ");
    printf(name); /* format string bug */
    puts("");

    printf("Tulis pesanmu: ");
    /* buffer overflow */
    gets(note);
    puts("Pesan diterima. Terima kasih!");
}

int main(void) {
    setup();
    vuln();
    puts("Sampai jumpa.");
    return 0;
}
