#!/usr/bin/env python3
"""Pack Android DTBO images (mkdtimg-compatible, big-endian v0 table)."""

import argparse
import struct

DTBO_MAGIC = 0xD7B7AB1E
HEADER_SIZE = 32
ENTRY_SIZE = 32
PAGE_SIZE = 2048


def align(value, alignment=PAGE_SIZE):
    return ((value + alignment - 1) // alignment) * alignment


def pack_dtbo(entries, out, pad_to=8388608):
    # entries: list of (path, id, rev, custom0, custom1)
    blobs = []
    for path, dt_id, rev, custom0, custom1 in entries:
        data = open(path, "rb").read()
        if data[:4] != b"\xd0\x0d\xfe\xed":
            raise ValueError(f"Not a DTB/DTBO: {path}")
        blobs.append((data, dt_id, rev, custom0, custom1))

    data_offset = HEADER_SIZE + ENTRY_SIZE * len(blobs)
    data_offset = align(data_offset, 64)

    table = bytearray(data_offset)
    struct.pack_into(
        ">8I",
        table,
        0,
        DTBO_MAGIC,
        0,  # total_size (patched at the end)
        HEADER_SIZE,
        ENTRY_SIZE,
        len(blobs),
        HEADER_SIZE,
        PAGE_SIZE,
        0,  # version
    )

    offset = data_offset
    for idx, (data, dt_id, rev, custom0, custom1) in enumerate(blobs):
        struct.pack_into(
            ">8I",
            table,
            HEADER_SIZE + idx * ENTRY_SIZE,
            len(data),
            offset,
            dt_id,
            rev,
            custom0,
            custom1,
            0,
            0,
        )
        offset += align(len(data), 64)

    total_size = align(offset, PAGE_SIZE)
    with open(out, "wb") as f:
        f.write(table)
        for data, *_ in blobs:
            f.write(data)
            f.write(b"\0" * (align(len(data), 64) - len(data)))
        if total_size > f.tell():
            f.truncate(total_size)
        if pad_to and pad_to > total_size:
            f.truncate(pad_to)

    with open(out, "r+b") as f:
        f.seek(4)
        f.write(struct.pack(">I", total_size))

    print(f"Packed {out}: {len(blobs)} dtbo entries, total={total_size}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--entry", action="append", required=True,
                        help="path,id,rev,custom0,custom1")
    parser.add_argument("--out", required=True)
    parser.add_argument("--pad-to", type=int, default=8388608)
    args = parser.parse_args()
    parsed = []
    for spec in args.entry:
        parts = spec.split(",")
        parsed.append((parts[0], int(parts[1], 0), int(parts[2], 0),
                       int(parts[3], 0), int(parts[4], 0)))
    pack_dtbo(parsed, args.out, args.pad_to)
