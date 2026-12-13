"""Recalculate the headline comparison from archived or regenerated CSVs."""
import argparse
import csv
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("folder", type=Path, nargs="?", default=Path(__file__).parent / "results")
folder = parser.parse_args().folder


def rows(name):
    with (folder / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


cap = {float(r["flex_v"]): r for r in rows("part1_matrix.csv") if r["policy"] == "CAP"}
base = float(cap[0]["real_cost"])
print("Shiftable share | Cost saving | Renewable curtailment")
for share in (0, 0.3, 0.6):
    saving = 1 - float(cap[share]["real_cost"]) / base
    print(f"{share:15.0%} | {saving:11.2%} | {float(cap[share]['curt_total']):21.2%}")

checks = rows("part1_verification.csv")
if len(checks) != 6:
    raise SystemExit("Expected six policy and flexibility combinations.")
for row in checks:
    for key in ("pass_dc_energy", "pass_buf_cyclic", "pass_buf_bounds", "pass_vre_avail", "pass_cap_binds"):
        if row[key] != "True":
            raise SystemExit(f"{row['flex']} {row['policy']} failed {key}")
print("All recorded Part 1 verification flags passed.")
