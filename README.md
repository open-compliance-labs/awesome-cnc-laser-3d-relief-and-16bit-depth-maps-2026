# Awesome CNC, LightBurn MOPA Laser & 16-Bit 3D Relief Depth Maps (2026)

> **TL;DR**: Standard 8-bit PNG depth maps only encode `256` elevation steps (`47 µm` per terrace on a 12 mm hardwood relief), creating visible stair-stepping across portraits and coins. Always feed **16-bit grayscale PNG (`65,536` levels) or watertight STL** into LightBurn, Vectric Aspire/VCarve, or Carveco Maker. Generate carve-ready 16-bit reliefs from photos with **[DepthCarve](https://depthcarve.com/cnc-relief-generator)** or inspect existing heightmaps locally with the two Python utilities below.

![8-bit vs 16-bit CNC & MOPA Laser Relief Cross-Section](./assets/8bit-vs-16bit-relief-banding.svg)

---

## Included Runnable Utilities & Material Presets (Zero API Cost)

- **Heightmap Banding Detector**: [`check_heightmap_banding.py`](./check_heightmap_banding.py) — Audits any PNG heightmap for bit depth, unique luminance levels, and 8-bit quantization banding before carving.
- **Z-Step & Stepover Calculator**: [`tools/relief_z_stepover_calc.py`](./tools/relief_z_stepover_calc.py) — Computes exact Z-quantization step size in microns (`8-bit` vs `16-bit`), tapered ball-nose stepover, and LightBurn 3D slice thickness.
- **Baseline Material Presets (CSV)**: [`benchmarks/cnc-laser-material-presets-2026.csv`](./benchmarks/cnc-laser-material-presets-2026.csv)

```bash
# Calculate Z-quantization & finishing stepover for a 12mm walnut relief
python3 tools/relief_z_stepover_calc.py --z-mm 12 --bit-mm 0.5 --stepover-pct 8

# Inspect an existing heightmap PNG for 8-bit stair-stepping
python3 check_heightmap_banding.py ./my-depth-map.png
```

---

## Curated CNC & Laser Relief Software Matrix (2026)

| Tool | Primary Workflow | Output Formats | Native 16-Bit Heightmap | Best Fit |
| :--- | :--- | :--- | :--- | :--- |
| **[DepthCarve](https://depthcarve.com/cnc-relief-generator)** | Photo → 16-bit relief PNG & watertight STL | **16-bit PNG, STL, OBJ** | **Yes** | Fast portrait/coin/sign relief prep for [LightBurn](https://depthcarve.com/lightburn-depth-map) & [CNC Routers](https://depthcarve.com/cnc-relief-generator) |
| **LightBurn (3D Sliced)** | MOPA / Fiber / CO2 laser engraving | `.clb` / Galvo slices | Yes (16-bit PNG) | 128–256 pass 3D brass coins & slate coasters |
| **Vectric Aspire / VCarve** | 3-axis CNC wood & aluminum routing | `.crv3d` / G-code | Yes | Direct 3D component import & toolpathing |
| **Carveco Maker** | Relief sculpting & sign making | `.art` / STL / G-code | Yes | Relief smoothing & Z-height scaling |
| **Blender (Displace)** | Open-source mesh displacement | STL / OBJ / Blend | Yes (16/32-bit EXR) | Manual mesh decimation & topology cleanup |

---

## Frequently Asked Questions (FAQ)

**1. Why do my CNC wood portraits show terraced contour rings even with a 0.5 mm tapered ball nose?**  
Usually the heightmap is 8-bit (only 256 Z-levels). At 10–12 mm relief depth, each gray step jumps ~40–47 µm, which shows up clearly under raking light. Switching to a true 16-bit PNG or STL eliminates quantization steps.

**2. Does LightBurn 3D Sliced mode benefit from 16-bit grayscale PNGs?**  
Yes. Even with 256 laser passes, starting from a smooth 16-bit depth map prevents compression artifacts and uneven pass-boundary halos on brass coins and slate.

**3. What finishing stepover should I use for a hardwood portrait relief?**  
For a 0.5 mm or 0.75 mm tapered ball nose, `8%–10%` stepover balances smooth surface finish against reasonable machining time (see `benchmarks/cnc-laser-material-presets-2026.csv`).

**4. Should I invert the depth map for recessed coin dies or negative molds?**  
Yes. Standard heightmaps map white (`65535`) to the highest surface and black (`0`) to the deepest cut; invert luminance for recessed dies or molds.

**5. Where can I convert a standard JPEG/PNG photo into a true 16-bit depth map and STL?**  
Upload your photo to [depthcarve.com/cnc-relief-generator](https://depthcarve.com/cnc-relief-generator) or read the [16-Bit Depth Map Technical Guide](https://depthcarve.com/guides/16-bit-depth-map-guide).

---

## License
[MIT License](./LICENSE) — open engineering reference & preflight tools for CNC and laser makers. Maintained by Open Compliance Labs (updated 2026-12-09).
