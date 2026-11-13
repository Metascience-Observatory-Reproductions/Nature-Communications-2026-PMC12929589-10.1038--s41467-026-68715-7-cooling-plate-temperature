"""Checks on Fig. 5b of PMC12929589 that need no random-number generator.

1. The 'cooling plate' column against the paper's description of the cooling plate.
2. Is it noise? Distribution, autocorrelation, point-to-point swings.
3. Printed precision of each data column in the sheet.
4. The summary numbers the text and the figure give for Fig. 5b, recomputed from the sheet.

Run:  python checks.py      (numpy and scipy)
"""

import csv
from pathlib import Path

import numpy as np
from scipy.stats import kstest

rows = list(csv.DictReader(open(Path(__file__).resolve().parent / "fig5b.csv", encoding="utf-8")))


def col(k):
    return np.array([float(r[k]) for r in rows if r[k] != ""])


tm, mag = col("Time (col B)"), col("magnetic regulation")
tp, pcm = col("Time (col D)"), col("composite PCM")
tc, cool = col("Time (col F)"), col("cooling plate")

print("1. 'cooling plate' vs the paper")
print('   Results: "the cooling plate supplied by 5 °C cycled liquid is implemented as the low-temperature environment".')
print('   Methods: "a water-cooling bath, which provides constant water of 5 °C"; thermocouple "accuracy of 0.1 °C".')
print(f"   n = {len(cool)}  mean {cool.mean():.4f}  SD {cool.std(ddof=1):.4f}  min {cool.min():.5f}  max {cool.max():.5f}")
within = int((abs(cool - 5) <= 0.1).sum())
print(f"   values within 0.1 degC of 5: {within} of {len(cool)} ({within / len(cool):.0%}); "
      f"within 0.5: {int((abs(cool - 5) <= 0.5).sum())} of {len(cool)}")

print("\n2. Distribution of the column")
ks = kstest(cool, "uniform", args=(4.5, 1.0))
print(f"   Kolmogorov-Smirnov vs uniform on [4.5, 5.5]: D = {ks.statistic:.3f}, p = {ks.pvalue:.2f}")
print(f"   counts in five equal bins of 4.5-5.5: {np.histogram(cool, bins=np.linspace(4.5, 5.5, 6))[0].tolist()}"
      f"  (SD of a uniform of width 1: {1 / np.sqrt(12):.4f})")
print(f"   lag-1 autocorrelation of the column: {np.corrcoef(cool[:-1], cool[1:])[0, 1]:+.3f}")
dt, dc = np.diff(tc), np.abs(np.diff(cool))
print(f"   sample spacing {dt.min():.0f}-{dt.max():.0f} s; largest change between neighbouring samples "
      f"{dc.max():.3f} degC (mean {dc.mean():.3f}); changes above 0.5 degC: {int((dc > 0.5).sum())} of {len(dc)}")
print(f"   the bounds 4.5 and 5.5 are never reached: min {cool.min() - 4.5:.5f} above 4.5, max {5.5 - cool.max():.5f} below 5.5")

print("\n3. Decimals printed, by column (number of cells with 0, 1, 2, ... decimals)")
for k in ("magnetic regulation", "composite PCM", "cooling plate"):
    dec = [len(r[k].split(".")[1]) if "." in r[k] else 0 for r in rows if r[k] != ""]
    print(f"   {k:20s} n = {len(dec):3d}  {np.bincount(dec).tolist()}  max {max(dec)}")

print("\n4. Summary numbers for Fig. 5b recomputed from the sheet (cycle = 90 min = 5400 s; times in s)")
print("   Text: 'At the end of the first cycle, the maximum temperature is reduced by 6.7 degC';")
print("   figure annotations: 'dT = 46.5 degC' (magnetic) and 'dT = 57.3 degC' (composite), difference 10.8 degC.")
for name, t, v in (("magnetic regulation", tm, mag), ("composite PCM", tp, pcm)):
    for a in (0, 5400, 10800):
        s = (t >= a) & (t < a + 5400)
        print(f"   {name:20s} cycle starting {a:5d} s: max {v[s].max():7.4f} at {t[s][v[s].argmax()]:.0f} s, min {v[s].min():7.4f}")
print(f"   first-cycle maxima differ by {pcm[tp < 5400].max() - mag[tm < 5400].max():.3f} degC (text: 6.7)")
print(f"   third cycle, max minus last value: magnetic {mag[tm >= 10800].max() - mag[-1]:.2f}, "
      f"composite {pcm[tp >= 10800].max() - pcm[-1]:.2f}  (figure: 46.5 and 57.3)")
