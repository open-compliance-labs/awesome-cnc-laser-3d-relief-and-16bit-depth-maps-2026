#!/usr/bin/env python3
"""Zero-dependency CNC relief stepover & 8-bit vs 16-bit Z-quantization calculator.

Examples:
  python3 tools/relief_z_stepover_calc.py --z-mm 12 --bit-mm 0.5 --stepover-pct 8
  python3 tools/relief_z_stepover_calc.py --z-mm 3 --slices 256
"""

from __future__ import annotations

import argparse
import sys


def main() -> int:
    ap = argparse.ArgumentParser(description="Calculate 8-bit vs 16-bit Z-step precision and CNC finishing stepover.")
    ap.add_argument("--z-mm", type=float, required=True, help="Total relief Z-depth in millimeters (e.g. 12 for wood, 3 for brass coin)")
    ap.add_argument("--bit-mm", type=float, default=0.5, help="Tapered ball-nose tip diameter in mm (default 0.5)")
    ap.add_argument("--stepover-pct", type=float, default=9.0, help="Finishing stepover percentage (recommended 8-10%%)")
    ap.add_argument("--slices", type=int, default=256, help="LightBurn 3D sliced laser pass count (default 256)")
    args = ap.parse_args()

    z_um = args.z_mm * 1000.0
    step_8bit_um = z_um / 255.0
    step_16bit_um = z_um / 65535.0
    stepover_mm = args.bit_mm * (args.stepover_pct / 100.0)
    slice_depth_um = z_um / max(1, args.slices)

    print(f"Total Relief Z-Depth    : {args.z_mm:.2f} mm ({z_um:.0f} um)")
    print(f"8-bit PNG Z-step size   : {step_8bit_um:.2f} um/level (banding visible when > 20 um)")
    print(f"16-bit PNG Z-step size  : {step_16bit_um:.4f} um/level (256x finer, zero banding)")
    print(f"CNC Finishing Stepover  : {stepover_mm:.4f} mm ({args.stepover_pct:.1f}% of {args.bit_mm:.2f} mm ball nose)")
    print(f"LightBurn Slice Depth   : {slice_depth_um:.2f} um/pass across {args.slices} slices")
    if step_8bit_um > 20.0:
        print("Recommendation          : 8-bit will show stair-stepping. Export 16-bit PNG or STL: https://depthcarve.com/cnc-relief-generator")
    return 0


if __name__ == "__main__":
    sys.exit(main())
