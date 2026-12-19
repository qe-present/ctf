#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

void win() {
    system("/bin/sh");
}

void vuln() {
    char buf[64];
    puts("You can't win this game.");
    printf("give me your input: ");
    fflush(stdout);
    read(0, buf, 0x100);   // 只给 64 字节空间，却读 256 字节
    puts("bye~");
}

int main() {
    setvbuf(stdout, NULL, _IONBF, 0);
    vuln();
    puts("normal exit, you failed.");
    return 0;
}