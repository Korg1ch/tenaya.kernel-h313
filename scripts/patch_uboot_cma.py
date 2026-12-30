#!/usr/bin/env python3
"""Safely patch Allwinner U-Boot env partition (mmcblk0p2) to raise cma=64M -> cma=192M with CRC32."""
import struct
import sys
import zlib


def main():
    if len(sys.argv) < 3:
        print(f"Usage: {sys.argv[0]} <env_in.bin> <env_out.bin> [target_cma=192M]")
        sys.exit(1)

    in_path, out_path = sys.argv[1], sys.argv[2]
    target_cma = sys.argv[3] if len(sys.argv) > 3 else "192M"

    data = bytearray(open(in_path, "rb").read())
    if len(data) < 4096:
        raise SystemExit(f"Invalid env image size: {len(data)} bytes")

    stored_crc = struct.unpack_from("<I", data, 0)[0]
    body = data[4:]
    calc_crc = zlib.crc32(body) & 0xFFFFFFFF
    if stored_crc != calc_crc:
        raise SystemExit(f"CRC32 mismatch on input! stored=0x{stored_crc:08x} calc=0x{calc_crc:08x}")

    end = body.find(b"\x00\x00")
    if end < 0:
        raise SystemExit("Could not locate double-NUL end of U-Boot env")

    entries = body[:end].split(b"\x00")
    patched = False
    new_entries = []
    for entry in entries:
        if entry.startswith(b"cma="):
            new_entries.append(f"cma={target_cma}".encode("ascii"))
            patched = True
        else:
            new_entries.append(entry)

    if not patched:
        new_entries.append(f"cma={target_cma}".encode("ascii"))

    new_body = b"\x00".join(new_entries) + b"\x00\x00"
    if len(new_body) > len(body):
        raise SystemExit("Patched env exceeds partition size")

    padded_body = new_body + b"\x00" * (len(body) - len(new_body))
    new_crc = zlib.crc32(padded_body) & 0xFFFFFFFF
    out = struct.pack("<I", new_crc) + padded_body
    open(out_path, "wb").write(out)
    print(f"[OK] Patched cma={target_cma} -> {out_path} (CRC32: 0x{stored_crc:08x} -> 0x{new_crc:08x})")


if __name__ == "__main__":
    main()
