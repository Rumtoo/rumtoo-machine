#!/usr/bin/env python3
"""Zero-dependency sink-float brine dosing estimator (10-40 C).

Reads data/brine-density-curves-20c.csv and matches the interactive web tool at:
https://www.rumtoo.com/plastic-recycling-calculators/#sink-float
"""

import argparse
import csv
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "brine-density-curves-20c.csv"

SALT_CONFIG = {
    "nacl": ("NaCl", 1.0),
    "cacl2_94": ("CaCl2", 0.94),
    "cacl2_77": ("CaCl2", 0.77),
    "zncl2": ("ZnCl2", 1.0),
}


def load_curves() -> dict[str, list[tuple[float, float]]]:
    curves: dict[str, list[tuple[float, float]]] = {}
    with DATA_FILE.open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            salt = row["salt"]
            curves.setdefault(salt, []).append(
                (float(row["wt_percent_anhydrous"]), float(row["density_20c_g_cm3"]))
            )
    return curves


def wt_from_density_20c(points: list[tuple[float, float]], rho20: float) -> float | None:
    if rho20 <= points[0][1]:
        return 0.0
    if rho20 > points[-1][1]:
        return None
    for (w0, d0), (w1, d1) in zip(points, points[1:]):
        if d0 <= rho20 <= d1:
            return w0 + ((rho20 - d0) / (d1 - d0)) * (w1 - w0)
    return None


def main() -> None:
    parser = argparse.ArgumentParser(description="Estimate brine salt dosing for plastic sink-float tanks.")
    parser.add_argument("--salt", choices=SALT_CONFIG.keys(), default="nacl", help="Salt type and purity preset.")
    parser.add_argument("--density", type=float, required=True, help="Target brine density (g/cm3) at operating temp.")
    parser.add_argument("--volume", type=float, default=4.0, help="Working tank volume (m3). Default: 4.0.")
    parser.add_argument("--temp", type=float, default=20.0, help="Operating temperature (10-40 C). Default: 20.0.")
    args = parser.parse_args()

    salt_key, purity = SALT_CONFIG[args.salt]
    points = load_curves()[salt_key]
    dt = args.temp - 20.0
    water_rho_t = 0.9982 - 0.00025 * dt

    wt_est = wt_from_density_20c(points, args.density)
    if wt_est is None:
        wt_est = wt_from_density_20c(points, args.density + 0.00045 * dt)
        if wt_est is None:
            raise SystemExit(
                f"Target density {args.density:.3f} g/cm3 exceeds the {salt_key} 20 C curve max ({points[-1][1]:.3f})."
            )

    k = 0.00025 + 0.000011 * wt_est
    rho20 = args.density + k * dt
    wt_final = wt_from_density_20c(points, rho20)
    if wt_final is None:
        raise SystemExit(
            f"Temperature-adjusted density rho20={rho20:.3f} g/cm3 exceeds the {salt_key} curve max ({points[-1][1]:.3f})."
        )

    total_mass_kg = args.volume * 1000.0 * args.density
    pure_salt_kg = total_mass_kg * wt_final / 100.0
    commercial_salt_kg = pure_salt_kg / purity
    water_l = max(0.0, (total_mass_kg - commercial_salt_kg) / water_rho_t)

    print(f"Salt:            {args.salt} (purity {purity*100:.0f}%)")
    print(f"Target density:  {args.density:.3f} g/cm3 at {args.temp:.1f} C (equiv. rho20 ~{rho20:.3f} g/cm3)")
    print(f"Active wt%:      {wt_final:.1f}% anhydrous")
    print(f"Tank volume:     {args.volume:.2f} m3 (total mass ~{total_mass_kg:,.0f} kg)")
    print(f"Commercial salt: ~{commercial_salt_kg:,.0f} kg")
    print(f"Added water:     ~{water_l:,.0f} L")
    print("Note: Verify final cut point with a calibrated hydrometer at operating temperature.")


if __name__ == "__main__":
    main()
