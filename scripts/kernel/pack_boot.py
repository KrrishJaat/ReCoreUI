#!/usr/bin/env python3
"""Pack an Android boot image (header v2, 2048-byte pages) for Exynos 850 devices."""

import argparse
import struct

PAGE_SIZE = 2048
HEADER_VERSION = 2
BOOT_MAGIC = b"ANDROID!"


def align(value, alignment=PAGE_SIZE):
    return ((value + alignment - 1) // alignment) * alignment


def pack_boot(kernel, ramdisk, cmdline, name, out):
    kernel = open(kernel, "rb").read()
    ramdisk = open(ramdisk, "rb").read()

    name = name.encode("utf-8")[:15].ljust(16, b"\0")
    cmdline = cmdline.encode("utf-8")[:511].ljust(512, b"\0")

    header = bytearray(1648)
    header[0:8] = BOOT_MAGIC
    struct.pack_into(
        "<10I",
        header,
        8,
        len(kernel),
        0x10008000,
        len(ramdisk),
        0x11000000,
        0,
        0x10F00000,
        0x10000100,
        PAGE_SIZE,
        HEADER_VERSION,
        0,
    )
    header[48:64] = name
    header[64:576] = cmdline
    header[576:608] = b"\0" * 32  # id
    header[608:1632] = b"\0" * 1024  # extra cmdline
    # recovery_dtbo_size = 0, recovery_dtbo_offset = 0x67c (unused)

    kernel_offset = PAGE_SIZE
    ramdisk_offset = kernel_offset + align(len(kernel))
    total_size = ramdisk_offset + align(len(ramdisk))

    with open(out, "wb") as f:
        f.write(header)
        f.seek(kernel_offset)
        f.write(kernel)
        f.seek(ramdisk_offset)
        f.write(ramdisk)
        f.truncate(total_size)

    print(f"Packed {out}: kernel={len(kernel)} ramdisk={len(ramdisk)} total={total_size}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--kernel", required=True)
    parser.add_argument("--ramdisk", required=True)
    parser.add_argument("--cmdline", required=True)
    parser.add_argument("--name", default="SRPTJ05C009")
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    pack_boot(args.kernel, args.ramdisk, args.cmdline, args.name, args.out)
