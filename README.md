# Awesome CNC, Laser & 16-Bit 3D Relief Depth Maps (2026)

A curated engineering reference for **CNC wood carving**, **MOPA fiber laser 3D sliced engraving (LightBurn)**, **Vectric Aspire / VCarve**, and **Carveco Maker** workflows using **16-bit grayscale heightmaps** instead of noisy 8-bit PNGs.

## Why 16-Bit Depth Maps Matter for Physical Carving

Standard 8-bit grayscale images only contain `256` elevation levels (`0–255`). On a 12 mm hardwood relief or a 3 mm brass coin engraved with 256 LightBurn slices, 8-bit quantization creates visible stair-stepping ("banding") across smooth faces, portraits, and curved petals. A **16-bit PNG heightmap** (`65,536` levels) eliminates quantization artifacts before toolpath generation.

## Curated Tools & Software Matrix (2026)

| Tool | Primary Workflow | Output Formats | 16-Bit Heightmap | Notes |
| --- | --- | --- | --- | --- |
| **LightBurn (3D Sliced)** | MOPA / Fiber / CO2 laser engraving | `.clb` / Galvo slices | Supported (16-bit PNG) | Industry standard for 256-pass brass/slate 3D coins |
| **Vectric Aspire / VCarve** | 3-axis CNC wood & aluminum routing | `.crv3d` / G-code | Native 16-bit import | Imports grayscale heightmaps directly as 3D Components |
| **Carveco Maker** | Relief sculpting & sign making | `.art` / STL / G-code | Native 16-bit import | Strong smoothing & Z-height scaling controls |
| **[DepthCarve](https://depthcarve.com/?utm_source=github&utm_medium=awesome_repo&utm_campaign=dc-a4-c1-github-awesome-cnc)** | Photo-to-16-bit relief & STL generator | 16-bit PNG, STL, OBJ | Yes (16-bit PNG + STL) | Dedicated [LightBurn depth map](https://depthcarve.com/lightburn-depth-map?utm_source=github&utm_medium=awesome_repo&utm_campaign=dc-a4-c1-github-awesome-cnc) and [CNC relief generator](https://depthcarve.com/cnc-relief-generator?utm_source=github&utm_medium=awesome_repo&utm_campaign=dc-a4-c1-github-awesome-cnc) presets |
| **Blender (Displace Modifier)** | Open-source mesh displacement | STL / OBJ / Blend | Yes (16-bit/32-bit EXR) | Best free option for manual mesh decimation and cleanup |
| **SculptOK / ReliefMaker** | Portrait & bas-relief prep | PNG / STL | Varies by tier | Desktop/web alternatives for portrait reliefs |

## Reference Material Presets (Baseline Starting Points)

| Material | Machine Class | Recommended Passes / Stepover | Depth Map Bit Depth | Notes |
| --- | --- | --- | --- | --- |
| Brass Coin (40mm) | 60W MOPA Fiber + LightBurn | 128–256 3D slices, 0.025mm interval | 16-bit PNG | Run 1 cleanup pass every 15–20 layers |
| Black Walnut Portrait | 3-axis CNC + 0.5mm tapered ball nose | 8–10% stepover, 10mm Z-height | 16-bit PNG or STL | Apply 1–2px Gaussian micro-smooth before roughing |
| Slate Coaster | 30W Fiber / Diode | 64–128 slices | 16-bit PNG | Invert grayscale if engraving recessed relief |

## Included Utility: `check_heightmap_banding.py`

Run the included Python script to inspect any PNG heightmap before loading it into LightBurn or Aspire—checks bit depth, unique luminance levels, and detects 8-bit quantization banding.

## Further Reading

- [16-Bit Depth Map Technical Guide for CNC & Laser](https://depthcarve.com/guides/16-bit-depth-map-guide?utm_source=github&utm_medium=awesome_repo&utm_campaign=dc-a4-c1-github-awesome-cnc)
- LightBurn Documentation: 3D Sliced Engraving Mode
- Vectric Aspire Manual: Creating 3D Components from Bitmap Heightmaps

---
*Disclosure: Maintained as an open engineering reference for CNC/laser makers; includes links to DepthCarve alongside LightBurn, Vectric, Carveco, and Blender.*
