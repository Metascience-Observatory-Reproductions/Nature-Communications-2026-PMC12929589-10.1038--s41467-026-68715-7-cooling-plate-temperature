# Reproducing data in "Dynamic thermal management under variable operating conditions through magnetic field control" with a random number generator

**Summary**

- All 140 values in the "cooling plate" column of sheet `Fig. 5b` of the paper's Source data
  (`41467_2026_68715_MOESM3_ESM.xlsx`, cells G3:G142) are reproduced at the printed 5 decimals by
  `4.5 + rand`, the draws at stream positions 280-419 of MATLAB's default random stream (Mersenne Twister, seed 5489).
- The paper presents the column as the recorded temperature of the cooling plate in Fig. 5b, and
  describes the cooling plate as held at "constant water of 5 °C". It does not say the values
  were simulated or randomised.
- The values are uniform on 4.5-5.5 °C with no autocorrelation, and swing by up to 0.97 °C between
  samples a few seconds to minutes apart. The Methods give the thermocouple accuracy as 0.1 °C.
- The other two data columns of the sheet (magnetic regulation, composite PCM) are not reproduced by any indexed generator or seed.

## Paper

He J., Yang L., Wang Q., Mohamad A., Chu W. "Dynamic thermal management under variable operating
conditions through magnetic field control." *Nature Communications* 2026; 17: 1958.
[doi:10.1038/s41467-026-68715-7](https://doi.org/10.1038/s41467-026-68715-7) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC12929589). Xi'an Jiaotong University, Peking University, University of Calgary.

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

Sheet `Fig. 5b` of the Source data file has six columns: three "Time" columns, each followed by a
temperature series named "magnetic regulation" (98 rows), "composite PCM" (101 rows) and
"cooling plate" (140 rows). `fig5b.csv` transcribes the sheet (the three "Time" headers are
labelled by their column letter). The Fig. 5 caption says of panel b: "Transient temperature variation properties of electronic
devices through continuous operating cycles." It ends: "Source data are provided as a Source data file."
Figure 5b plots two sets of markers and a line, which the legend
labels as the cooling plate temperature, near 5 °C.

What the paper says about the cooling plate:

- Results, "Dynamic tuning test": "the cooling plate supplied by 5 °C cycled liquid is
  implemented as the low-temperature environment."
- Methods, "Dynamic tuning test": "The cooling plate is connected to a water-cooling bath, which
  provides constant water of 5 °C with a maximum refrigeration power of 1200 W." and "The transient
  temperature at various locations within the experimental system is measured using T-type
  thermocouples (Omega), which offer an accuracy of 0.1 °C."
- Data availability: "Source data are provided with this paper."

The paper does not describe the cooling plate series as simulated, random or illustrative.

## Finding

```matlab
rng('default')                    % fresh MATLAB session: Mersenne Twister, seed 5489
u = rand(420, 1);
cooling_plate = 4.5 + u(281:420); % draws 280-419 (0-based); 140 values, 4.5 to 5.5
```

- The 140 values equal `np.random.uniform(4.5, 5.5, 140)` after the first 280 draws, rounded to
  5 decimals. The largest difference between published and generated is 4.95 × 10⁻⁶, below half a printed step (5 × 10⁻⁶).
- The map is `4.5 + 1 × u` with round parameters. The screen's free fit gave 4.5000002 + 0.9999995 × u.
- The rows are in generation order, one draw per row, in the order the column is stored.
- The paper does not say the values were simulated. Nothing else in the sheet continues the stream (see "Not explained").

Run `python replay.py` (NumPy only). It writes `compare.csv`, exits non-zero on any mismatch and prints:

    140 of 140 cells reproduced at the printed precision (5 decimals).

`octave --no-gui --quiet replay.m` (or MATLAB) prints
`140 of 140 cells reproduced in MATLAB/Octave (cooling plate, 4.5 + u(281:420)).`

## Published vs generated values

<table>
<tr><th rowspan="2">sheet row</th><th rowspan="2">Time</th><th colspan="3">cooling plate</th></tr>
<tr><th>published</th><th>generated (rounded to 5 decimals)</th><th>diff (exact)</th></tr>
<tr><td>3</td><td>0</td><td>4.53054</td><td>4.53054</td><td>-9.46e-07</td></tr>
<tr><td>4</td><td>12</td><td>5.24407</td><td>5.24407</td><td>-4.26e-06</td></tr>
<tr><td>5</td><td>25</td><td>5.00002</td><td>5.00002</td><td>-2.44e-06</td></tr>
<tr><td>6</td><td>40</td><td>4.97992</td><td>4.97992</td><td>-2.14e-06</td></tr>
<tr><td>7</td><td>60</td><td>5.40472</td><td>5.40472</td><td>-2.24e-06</td></tr>
<tr><td colspan="5">&hellip; 132 more rows in <code>compare.csv</code> &hellip;</td></tr>
<tr><td>140</td><td>15600</td><td>4.82515</td><td>4.82515</td><td>4.32e-06</td></tr>
<tr><td>141</td><td>15800</td><td>4.60563</td><td>4.60563</td><td>7.97e-07</td></tr>
<tr><td>142</td><td>16000</td><td>5.11096</td><td>5.11096</td><td>1.34e-06</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **The column does not look like a thermocouple record of a 5 °C bath.** Mean 4.988 °C, SD 0.286
   (a uniform of width 1 has 0.289). The Kolmogorov-Smirnov test against uniform on [4.5, 5.5] gives
   p = 0.75. Only 33 of 140 values are within 0.1 °C of 5 (the thermocouple accuracy the paper states), and all 140 are within 0.5 °C.
2. **No autocorrelation.** The lag-1 autocorrelation is -0.005. Neighbouring samples, 5 to 250 s
   apart, differ by 0.33 °C on average and by up to 0.969 °C; 32 of 139 steps exceed 0.5 °C.
3. **Printed precision differs from the other columns.** 131 cooling plate cells have 5 decimals and 9 have 4
   (a trailing zero). The magnetic regulation column has at most 4 decimals (mostly 1-2), and composite PCM at most 2.
4. **The paper's summary numbers for Fig. 5b only partly recompute from the sheet.** The 10.8 °C
   in the text equals the difference of the figure's annotations (57.3 - 46.5). From the sheet, the
   third-cycle maximum minus the last value is 57.00 (composite) and 47.07 (magnetic), and the
   first-cycle maxima differ by 7.27 °C, where the text says 6.7 °C. These numbers do not depend on the cooling plate column.

## Not explained

- **Draws 0-279 and 420 onward.** No other column or sheet of the workbook was found on this stream.
  The screen of the whole workbook (21,641 sequences) gave one hit, this column; a second screen
  of the three data columns of `Fig. 5b` (`screen/`) gave the same single hit. The 280 earlier draws
  could have been used by something not in the sheet.
- **The magnetic regulation and composite PCM columns.** Not reproduced by any indexed generator or seed.
- **The summary numbers in observation 4.** They may use raw logger data that is not in the sheet.
- **Why the values are in the Source data.** Placeholder values left in a plotted series, a stand-in for a missing record, or a data-handling step we cannot see would each fit the numbers; none can be established from the files.

## Open checks

- Whether the plotted "cooling plate temperature" line in Fig. 5b is drawn from these 140 values. At the axis scale
  (0-80 °C), a ±0.5 °C spread is thinner than the line, so the figure cannot confirm or exclude it.
- Whether the raw thermocouple file for the cooling plate exists (the Source data is the only supplied data).
- No earlier version (preprint, thesis) of the work was found by a web search.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-11).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match. It does not establish how or why the values entered the paper's Source data.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41467_2026_68715_MOESM3_ESM.xlsx [Fig. 5b], column 'cooling plate' | `np.random.seed(5489)`, then `4.5 + 1 * np.random.random_sample(420)` | `rng('default')`, then `4.5 + 1 * rand(420, 1)` | 280–419 | 140 of 140 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `fig5b.csv` | sheet `Fig. 5b` of the Source data, transcribed (all six columns, 140 rows) |
| `replay.py` | regenerates the cooling plate column with NumPy and compares every cell; exits non-zero on any mismatch |
| `replay.m`, `mt19937_seed5489_state.txt` | the same recipe in MATLAB / GNU Octave (Octave loads the state file) |
| `checks.py` | consistency checks that need no generator |
| `compare.csv` | published, generated (exact output) and diff (published - generated), written by `replay.py` |
| `screen/` | the `rngdetect screen` run on the three data columns of `Fig. 5b` (input, output, log) |
| `sources/` | the Source data workbook, for local reference; not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Acknowledgements). "Q.W. thanks support by the National Natural Science Foundation of China (no. 52130609). J.H. acknowledges the support by the National Natural Science Foundation of China Youth Basic Research Project (no. 524B2079)."
