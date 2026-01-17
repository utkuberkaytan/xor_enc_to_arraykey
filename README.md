XOR Encoder for C# Byte Arrays

This repository contains a small Python 3 script that takes a raw shellcode binary (.bin) file, applies XOR encoding with a predefined byte-array key, and prints the encoded output as a ready-to-use C# byte[].

The script is designed for scenarios where shellcode must be embedded into C# source code while avoiding static plaintext byte patterns.

Features

XOR encoding with a configurable multi-byte key

Outputs valid C# byte[] syntax

Clean, readable formatting (16 bytes per line)

No external dependencies (Python standard library only)

How It Works

Each byte of the input file is XOR’ed with a repeating key sequence:

encoded_byte = original_byte ^ key[index % key_length]


The resulting bytes are printed in hexadecimal format, suitable for direct inclusion in C# code.

Usage
python3 xor_enc_to_csharp_arraykey.py -p shellcode.bin


Arguments:

-p, --path : Path to the input shellcode .bin file (required)

Example Output
byte[] enc = new byte[] {
    0xA1, 0xF3, 0x4C, 0x92, 0x18, 0x7B, 0xEE, 0x01,
    ...
};
// length = 512, key = 0x37, 0x42, 0x99, 0x10

Key Configuration

The XOR key is defined at the top of the script:

KEY = [0x37, 0x42, 0x99, 0x10]


For correct decoding, the same key and order must be used on the C# side.

Requirements

Python 3.x

A raw shellcode binary file (.bin)

Intended Use

This project is intended for educational, research, and legitimate security development purposes such as:

Malware analysis labs

Red team tooling

Payload obfuscation experiments

Use responsibly and within applicable laws and regulations.

License

MIT License
