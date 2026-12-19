#include <stdio.h>
#include <unistd.h>

int main(void)
{
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stdin,  NULL, _IONBF, 0);

    char buf[64];

    puts("=== Pwn 101 ===");
    printf("[+] your buffer is @ %p\n", buf);
    printf("[+] shellcode > ");

    read(STDIN_FILENO, buf, 0x200);   // 好像读得有点多？

    puts("[+] bye~");
    return 0;
}
