"""Regenerate the 'cooling plate' column of Fig. 5b (Source data, 41467_2026_68715_MOESM3_ESM.xlsx)
with NumPy only, and compare every cell with the published value.

The recipe: seed the legacy Mersenne Twister with 5489 (MATLAB's default stream), draw 420 uniform
numbers, drop the first 280 and add 4.5 to the next 140.

Writes compare.csv (published, generated = the generator's exact output, diff = published - generated)
and exits non-zero unless every cell equals the generated value rounded to the 5 decimals printed.

Run:  python replay.py      (numpy only)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "fig5b.csv", encoding="utf-8")))
data = [r for r in rows if r["cooling plate"] != ""]          # 140 rows (sheet rows 3-142)

rs = np.random.RandomState(5489)          # np.random.seed(5489); MATLAB rng('default')
stream = rs.random_sample(420)            # np.random.uniform(0, 1, 420)
generated = 4.5 + stream[280:420]         # = np.random.uniform(4.5, 5.5, 140) after 280 draws

out, n_ok, worst = [], 0, 0.0
for r, g in zip(data, generated):
    pub = float(r["cooling plate"])
    d = pub - g
    ok = abs(round(g, 5) - pub) < 1e-9    # printed value = generated value rounded to 5 decimals
    n_ok += ok
    worst = max(worst, abs(d))
    out.append({"sheet_row": r["sheet_row"], "Time (col F)": r["Time (col F)"],
                "cooling plate_published": r["cooling plate"], "cooling plate_generated": repr(float(g)),
                "cooling plate_diff": "0" if d == 0 else f"{d:.2e}"})

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print(f"cooling plate (Fig. 5b, sheet rows 3-142): draws 280-419 of the seed-5489 stream, 4.5 + u")
print(f"largest |published - generated| = {worst:.2e} (half a printed step is 5.00e-06)")
print(f"{n_ok} of {len(out)} cells reproduced at the printed precision (5 decimals).")
sys.exit(0 if n_ok == len(out) else 1)
