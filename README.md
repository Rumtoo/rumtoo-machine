# Plastic Recycling Engineering Data & Tools

Open-source reference datasets (CSV) and zero-dependency Python CLI utilities for industrial plastic recycling: sink-float density separation, brine dosing (NaCl / CaCl₂ / ZnCl₂ with 10–40 °C temperature compensation), and ASTM E11 / ISO 3310-1 mesh ↔ micron conversion.

Maintained by **Rumtoo Machinery** ([Technical Knowledge Base & Calculators](https://www.rumtoo.com/) · [Turnkey Machinery](https://www.recyclemachine.net/)).

## Contents

| Path | Description |
| :--- | :--- |
| [`data/plastic-density-chart.csv`](data/plastic-density-chart.csv) | 19 polymers, filled grades, and elastomers with g/cm³ density ranges, water behavior, and sorting caveats (FR-ABS, CaCO₃ uPVC, filled silicone) |
| [`data/brine-density-curves-20c.csv`](data/brine-density-curves-20c.csv) | 20 °C aqueous density curves for NaCl (0–26 wt%), CaCl₂ anhydrous (0–40 wt%), and ZnCl₂ (0–60 wt%) |
| [`data/astm-e11-mesh-to-micron.csv`](data/astm-e11-mesh-to-micron.csv) | 24-row ASTM E11 / ISO 3310-1 sieve table (10–400 mesh) with Old U.S. Std. (1961) cross-reference and recycling applications |
| [`tools/brine_dosing.py`](tools/brine_dosing.py) | CLI estimator for tank salt mass & added water volume with purity presets and 10–40 °C thermal drift correction |
| [`tools/mesh_converter.py`](tools/mesh_converter.py) | Bidirectional mesh ↔ µm ↔ mm converter using piecewise log-log interpolation |

> **Interactive Browser Calculators:** Prefer a UI with live overlap charts and shareable URLs? Use the free web tool at **[rumtoo.com/plastic-recycling-calculators](https://www.rumtoo.com/plastic-recycling-calculators/)**.

## Quick Start (Python 3, no dependencies)

### 1. Sink-float brine dosing

```bash
python3 tools/brine_dosing.py --salt nacl --density 1.108 --volume 4 --temp 35
```

```text
Salt:            nacl (purity 100%)
Target density:  1.108 g/cm3 at 35.0 C (equiv. rho20 ~1.114 g/cm3)
Active wt%:      15.7% anhydrous
Tank volume:     4.00 m3 (total mass ~4,432 kg)
Commercial salt: ~698 kg
Added water:     ~3,755 L
Note: Verify final cut point with a calibrated hydrometer at operating temperature.
```

Supported `--salt` presets:
- `nacl` (100% basis, up to 1.197 g/cm³ @ 20 °C)
- `cacl2_94` (94% anhydrous CaCl₂, up to ~1.396 g/cm³ @ 20 °C)
- `cacl2_77` (77% dihydrate CaCl₂ flake, up to ~1.396 g/cm³ @ 20 °C)
- `zncl2` (lab/specialty only, corrosive, up to 1.749 g/cm³ @ 20 °C)

### 2. ASTM E11 mesh ↔ micron conversion

```bash
python3 tools/mesh_converter.py --mesh 150
```

```text
Input/Result:      150.0 mesh = 100 um = 0.100 mm = 0.0039 in
Nearest ASTM E11:  140 mesh (106 um | Old U.S. 1961: 105 um)
Typical use:       Specialty chemical/adhesive powders
```

Also supports `--micron 250` and `--mm 0.425`.

## Key Reference Data

### Common Polymer Densities (Unfilled Virgin, g/cm³)

| Polymer | RIC | Density (g/cm³) | In Water (20 °C) | Overlap / Caveat |
| :--- | :---: | :---: | :---: | :--- |
| EPS Foam | 6 | 0.01–0.05 | Floats | Trapped air dominates |
| PP | 5 | 0.90–0.92 | Floats | 20% talc → ~1.04–1.07; 30% GF → ~1.12–1.18 |
| LDPE / LLDPE | 4 | 0.91–0.93 | Floats | Standard film floater |
| HDPE | 2 | 0.94–0.97 | Floats | Separates cleanly from PET |
| PS / HIPS | 6 | 1.04–1.07 | Sinks | Overlaps ABS |
| ABS | 7 | 1.04–1.07 | Sinks | FR-ABS (WEEE) climbs to 1.15–1.25 |
| PA6 / PA66 | 7 | 1.13–1.15 | Sinks | Hygroscopic |
| PMMA | 7 | 1.17–1.20 | Sinks | — |
| PC | 7 | 1.20–1.22 | Sinks | — |
| EPDM Rubber | — | 0.86–1.35 | Overlaps | Wide filler range |
| Silicone Rubber | — | 1.10–1.35 | Sinks | Silica-filled can reach ~1.50 |
| PVC (Rigid) | 3 | 1.30–1.45 | Sinks | Overlaps PET; filled uPVC up to 1.55+ |
| PET | 1 | 1.34–1.39 | Sinks | Needs NIR sorting to remove PVC |

Full 19-row dataset: [`data/plastic-density-chart.csv`](data/plastic-density-chart.csv).

## Methodology & Caveats

- **Brine curves:** Compiled from CRC Handbook / Engineering ToolBox 20 °C aqueous density references. Thermal drift uses `ρ(T) ≈ ρ₂₀ − k·(T − 20)` with `k = 0.00025 + 0.000011·wt%` across 10–40 °C. Always verify density with a calibrated hydrometer at operating temperature; CaCl₂ dissolves exothermically and must cool before measurement.
- **Sieve standards:** Current **ASTM E11 / ISO 3310-1** nominal apertures use the R20 preferred-number series (e.g., 40 mesh = 425 µm). Pre-1970 U.S. Standard (ASTM E11-61 / NBS) values (e.g., 420 µm) are provided for legacy drawings only — W.S. Tyler uses a different mesh numbering system.
- **Real feedstock:** Mineral/glass fillers, flame retardants, wetting agents, and trapped air bubbles shift effective cut points. Run a shredded flake bucket test before specifying equipment.

## Technical Guides & Equipment Resources

- **Engineering Guides & AI Index (Rumtoo):**
  - [Interactive Sink-Float & Mesh Calculators](https://www.rumtoo.com/plastic-recycling-calculators/)
  - [Plastic Density Chart Guide](https://www.rumtoo.com/plastic-density-chart/)
  - [Machine-readable index (`llms.txt`)](https://www.rumtoo.com/llms.txt) · [Equipment specs (`llms-equipment.txt`)](https://www.rumtoo.com/llms-equipment.txt) · [Guides summary (`llms-guides-index.txt`)](https://www.rumtoo.com/llms-guides-index.txt)
- **Commercial Machinery & Turnkey Lines (RecycleMachine):**
  - [Plastic Recycling Systems](https://www.recyclemachine.net/) · [Industrial Shredders](https://www.recyclemachine.net/plastic-shredders/) · [Sink-Float Separation Tanks](https://www.recyclemachine.net/sink-float-separation-tank/)
- **Multilingual Overview Archive:** [Español](README_es.md) · [Deutsch](README_de.md) · [Français](README_fr.md) · [Italiano](README_it.md) · [Nederlands](README_nl.md) · [Русский](README_ru.md) · [العربية](README_ar.md) · [简体中文](README_zh.md)

## License

Data and Python utilities are released under the [MIT License](LICENSE). See [`CITATION.cff`](CITATION.cff) for citation metadata.
