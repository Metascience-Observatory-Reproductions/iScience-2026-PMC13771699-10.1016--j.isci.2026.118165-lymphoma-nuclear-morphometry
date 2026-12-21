"""Regenerate the nuclear morphometry of the Diffuse Large B-cell Lymphoma and High-grade
B-cell Lymphoma rows of Table S1 (mmc2.xlsx, sheet Plan1) with NumPy's legacy generator,
seed 42, and compare every cell with the published table.

Writes compare.csv (published, generated, diff for each of the four columns) and exits
non-zero unless every compared cell equals the generated value rounded to 3 decimals.
NumPy only; no other package is needed.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
COLUMNS = ["Nucleus: Area", "Nucleus: Perimeter",
           "Nucleus: Circularity", "Nucleus: Eccentricity"]
SHORT = ["area", "perimeter", "circularity", "eccentricity"]

# --- the recipe -------------------------------------------------------------------------
N_DLBCL = 165            # sheet rows 47-211 (patients 45-209)
SKIPPED = 248            # normal draws 0-247 are used by no cell found in Table S1

rng = np.random.RandomState(42)                      # same stream as np.random.seed(42)
rng.normal(size=SKIPPED)                             # draws 0-247
area = np.clip(rng.normal(23.5, 2.5, N_DLBCL), 18, 28)            # draws 248-412
perimeter = np.clip(rng.normal(19.8, 1.2, N_DLBCL), 17, 22)       # draws 413-577
circularity = np.clip(rng.normal(0.74, 0.03, N_DLBCL), 0.68, 0.82)  # draws 578-742
eccentricity = np.clip(rng.normal(0.75, 0.04, N_DLBCL), 0.68, 0.82)  # draws 743-907
GEN = [area, perimeter, circularity, eccentricity]
FIRST_DRAW = [248, 413, 578, 743]

# --- which published row takes which generated value ------------------------------------
DLBCL_FIRST_ROW = 47     # sheet row of generated value 0
HGBL_ROWS = range(212, 225)        # the 13 High-grade B-cell Lymphoma rows
HGBL_SOURCE_FIRST = 148            # they repeat the values of DLBCL sheet rows 148-160

rows = list(csv.DictReader(open(HERE / "table_s1.csv", encoding="utf-8")))
by_row = {int(r["sheet_row"]): r for r in rows}

targets = []   # (sheet_row, index into the generated columns)
for k in range(N_DLBCL):
    targets.append((DLBCL_FIRST_ROW + k, k))
for j, row in enumerate(HGBL_ROWS):
    targets.append((row, HGBL_SOURCE_FIRST - DLBCL_FIRST_ROW + j))

out = []
n_ok = n_all = 0
per_col = {s: [0, 0] for s in SHORT}
per_group = {}
for row, k in targets:
    r = by_row[row]
    rec = {"sheet_row": row, "Patient": r["Patient"], "Diagnosis": r["Diagnosis"],
           "generated_index": k, "area_draw": FIRST_DRAW[0] + k}
    for col, s, g in zip(COLUMNS, SHORT, GEN):
        pub = float(r[col])
        gen = float(g[k])
        ok = abs(round(gen, 3) - pub) < 1e-9
        d = pub - gen
        rec[f"{s}_published"] = r[col]
        rec[f"{s}_generated"] = repr(gen)
        rec[f"{s}_diff"] = "0" if d == 0 else f"{d:.2e}"
        n_all += 1
        n_ok += ok
        per_col[s][0] += ok
        per_col[s][1] += 1
        g_ok = per_group.setdefault(r["Diagnosis"], [0, 0])
        g_ok[0] += ok
        g_ok[1] += 1
    out.append(rec)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]))
    w.writeheader()
    w.writerows(out)

print("Table S1 (mmc2.xlsx, sheet Plan1): NumPy RandomState(42), normal draws 248-907, clipped")
for s in SHORT:
    print(f"  {s:13s} {per_col[s][0]} of {per_col[s][1]} cells reproduced")
for g, (a, b) in per_group.items():
    print(f"  {g}: {a} of {b} cells reproduced")
print(f"{n_ok} of {n_all} cells reproduced at the printed precision (3 decimals).")
sys.exit(0 if n_ok == n_all else 1)
