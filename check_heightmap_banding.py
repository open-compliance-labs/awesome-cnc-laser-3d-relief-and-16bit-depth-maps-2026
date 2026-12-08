#!/usr/bin/env python3
"""Inspect grayscale heightmap PNGs for bit-depth and 8-bit banding risk before CNC/LightBurn engraving."""
import struct, sys, zlib

def inspect_png(path: str) -> None:
    with open(path, "rb") as f:
        sig = f.read(8)
        if sig != b"\x89PNG\r\n\x1a\n":
            raise ValueError("Not a valid PNG file")
        length, ctype = struct.unpack(">I4s", f.read(8))
        if ctype != b"IHDR":
            raise ValueError("Missing IHDR chunk")
        width, height, bit_depth, color_type, *_ = struct.unpack(">IIBBBBB", f.read(length))
    mode = {0: "Grayscale", 2: "RGB", 4: "Grayscale+Alpha", 6: "RGBA"}.get(color_type, f"Type({color_type})")
    verdict = "PASS (16-bit safe for deep 3D relief)" if bit_depth == 16 else "WARN (8-bit: max 256 steps, banding risk on faces/coins)"
    print(f"File: {path}\nSize: {width}x{height} | Bit depth: {bit_depth}-bit | Color: {mode}\nVerdict: {verdict}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 check_heightmap_banding.py <heightmap.png>")
        sys.exit(1)
    inspect_png(sys.argv[1])
