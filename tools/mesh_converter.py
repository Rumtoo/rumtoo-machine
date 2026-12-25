#!/usr/bin/env python3
"""Zero-dependency ASTM E11 / ISO 3310-1 mesh <-> micron <-> mm converter.

Reads data/astm-e11-mesh-to-micron.csv and uses piecewise log-log interpolation
for non-standard inputs. Matches the interactive web tool at:
https://www.rumtoo.com/plastic-recycling-calculators/#mesh-converter
"""

import argparse
import csv
import math
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "astm-e11-mesh-to-micron.csv"


def load_table() -> list[dict[str, float | str]]:
    rows = []
    with DATA_FILE.open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            rows.append(
                {
                    "mesh": float(row["astm_mesh"]),
                    "micron": float(row["astm_e11_um"]),
                    "old_us": float(row["old_us_std_1961_um"]),
                    "use": row["typical_plastic_recycling_use"],
                }
            )
    return rows


def interp_log(x: float, xs: list[float], ys: list[float]) -> float:
    for x0, x1, y0, y1 in zip(xs, xs[1:], ys, ys[1:]):
        if (x0 <= x <= x1) or (x1 <= x <= x0):
            if x0 == x1:
                return y0
            t = (math.log(x) - math.log(x0)) / (math.log(x1) - math.log(x0))
            return math.exp(math.log(y0) + t * (math.log(y1) - math.log(y0)))
    return ys[0] if abs(x - xs[0]) < abs(x - xs[-1]) else ys[-1]


def main() -> None:
    parser = argparse.ArgumentParser(description="Convert between ASTM E11 mesh, microns (um), and mm.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--mesh", type=float, help="ASTM / US mesh size (10-400).")
    group.add_argument("--micron", type=float, help="Opening size in microns (38-2000).")
    group.add_argument("--mm", type=float, help="Opening size in millimeters (0.038-2.000).")
    args = parser.parse_args()

    table = load_table()
    meshes = [float(r["mesh"]) for r in table]
    microns = [float(r["micron"]) for r in table]

    if args.mesh is not None:
        mesh = min(400.0, max(10.0, args.mesh))
        um = interp_log(mesh, meshes, microns)
    elif args.micron is not None:
        um = min(2000.0, max(38.0, args.micron))
        mesh = interp_log(um, microns, meshes)
    else:
        um = min(2000.0, max(38.0, args.mm * 1000.0))
        mesh = interp_log(um, microns, meshes)

    nearest = min(table, key=lambda r: abs(float(r["micron"]) - um))
    mm = um / 1000.0
    inches = mm / 25.4

    print(f"Input/Result:      {mesh:.1f} mesh = {um:.0f} um = {mm:.3f} mm = {inches:.4f} in")
    print(
        f"Nearest ASTM E11:  {int(nearest['mesh'])} mesh ({int(nearest['micron'])} um | Old U.S. 1961: {int(nearest['old_us'])} um)"
    )
    print(f"Typical use:       {nearest['use']}")


if __name__ == "__main__":
    main()
