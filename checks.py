"""Consistency checks on Table S1 that need no random-number generator.

Reads table_s1.csv (the transcription of mmc2.xlsx, sheet Plan1). Optionally compares it
with the copy in the authors' GitHub repository if that file has been downloaded to
sources/github/data_supplementary_table_8.xlsx (needs openpyxl).
"""

import csv
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
MORPH = ["Nucleus: Area", "Nucleus: Perimeter",
         "Nucleus: Circularity", "Nucleus: Eccentricity"]
rows = list(csv.DictReader(open(HERE / "table_s1.csv", encoding="utf-8")))
for r in rows:
    r["sheet_row"] = int(r["sheet_row"])
    r["Age"] = int(r["Age"])
    for c in MORPH:
        r[c] = float(r[c])

n_obs = 0


def obs(text):
    global n_obs
    n_obs += 1
    print(f"\n{n_obs}. {text}")


def mean(xs):
    return sum(xs) / len(xs)


# Results, "Cohort" and "Nuclear segmentation and morphometry extraction" sections
REPORTED = {
    "Aggressive B-cell Lymphoma": dict(
        n=278, age=46.13, age_range=(1, 89),
        area=(23.83, 17.70, 30.00), perimeter=(19.69, 16.50, 22.47),
        circularity=(0.752, 0.639, 0.872), eccentricity=(0.742, 0.650, 0.821)),
    "Indolent/Small B-cell Lymphoma": dict(
        n=128, age=58.4, age_range=(31, 95),
        area=(20.73, 14.89, 30.11), perimeter=(18.37, 15.21, 22.25),
        circularity=(0.784, 0.643, 0.872), eccentricity=(0.707, 0.046, 0.821)),
    "NK/T-cell Lymphoma": dict(
        n=86, age=38.9, age_range=(9, 90),
        area=(20.12, 16.37, 24.70), perimeter=(18.17, 16.54, 20.61),
        circularity=(0.755, 0.656, 0.819), eccentricity=(0.758, 0.728, 0.811)),
    "Reactive Lesions": dict(
        n=170, age=57.6, age_range=(12, 90),
        area=(20.58, 16.82, 27.18), perimeter=(18.03, 15.68, 21.82),
        circularity=(0.812, 0.701, 0.880), eccentricity=(0.697, 0.636, 0.769)),
}
KEYS = dict(zip(["area", "perimeter", "circularity", "eccentricity"], MORPH))

by_class = defaultdict(list)
by_diag = defaultdict(list)
for r in rows:
    by_class[r["Class"]].append(r)
    by_diag[r["Diagnosis"]].append(r)

# 1. group sizes
obs("Cases per class: Table S1 versus the Results ('Cohort').")
for cls, rep in REPORTED.items():
    print(f"   {cls:32s} table n = {len(by_class[cls]):3d}   Results n = {rep['n']}")
print(f"   total: table {len(rows)}, Results classes sum to "
      f"{sum(v['n'] for v in REPORTED.values())}; the Summary says '610 cases'.")
# Table S3 (Document S1, mmc1.pdf), row "Total of cases"
S3_TOTALS = {"Burkitt Lymphoma": 44, "Diffuse Large B-cell Lymphoma": 165,
             "High-grade B-cell Lymphoma": 13, "Lymphoblastic Lymphoma": 26,
             "Plasmablastic Lymphoma": 30, "Follicular Lymphoma": 49, "MALT Lymphoma": 41,
             "Mantle-cell Lymphoma": 22, "Natural-killer T-cell Lymphoma, nasal type": 71,
             "Reactive Follicular Hyperplasia": 149}
same = all(len(by_diag[d]) == n for d, n in S3_TOTALS.items())
print(f"   Table S3 'Total of cases' per diagnosis equals the Table S1 row counts: {same} "
      f"(sum {sum(S3_TOTALS.values())})")

# 2. reported summaries recomputed from the table
obs("Results summaries recomputed from Table S1 (mean, min, max; text value in brackets).")
summary_match = {}
for cls, rep in REPORTED.items():
    g = by_class[cls]
    ages = [r["Age"] for r in g]
    ok_all = True
    line = (f"   {cls}: age mean {mean(ages):.2f} [{rep['age']}], "
            f"range {min(ages)}-{max(ages)} [{rep['age_range'][0]}-{rep['age_range'][1]}]")
    print(line)
    ok_all &= round(mean(ages), 2 if cls.startswith("Aggr") else 1) == rep["age"]
    ok_all &= (min(ages), max(ages)) == rep["age_range"]
    for key, col in KEYS.items():
        xs = [r[col] for r in g]
        m_, lo, hi = rep[key]
        dec = 2 if m_ > 2 else 3
        got = (round(mean(xs), dec), round(min(xs), 2 if m_ > 2 else 3),
               round(max(xs), 2 if m_ > 2 else 3))
        same = got == (round(m_, dec), lo, hi)
        ok_all &= same
        print(f"      {key:12s} mean {mean(xs):.4f} [{m_}]  min {min(xs)} [{lo}]  "
              f"max {max(xs)} [{hi}]  {'agrees' if same else 'differs'}")
    summary_match[cls] = ok_all
    print(f"      -> every reported figure for this class agrees with the table: {ok_all}")

# 3. HGBL rows repeat DLBCL rows
obs("High-grade B-cell Lymphoma rows 212-224 against Diffuse Large B-cell Lymphoma rows 148-160.")
byrow = {r["sheet_row"]: r for r in rows}
same_morph = sum(byrow[212 + j][c] == byrow[148 + j][c] for j in range(13) for c in MORPH)
same_clin = sum(byrow[212 + j][c] == byrow[148 + j][c]
                for j in range(13) for c in ["Age", "Sex", "Anatomical location"])
print(f"   morphometry cells equal: {same_morph} of 52; "
      f"age/sex/site cells equal: {same_clin} of 39")

# 4. values held at a bound in the DLBCL rows
obs("Diffuse Large B-cell Lymphoma rows (47-211): printed values at the clip bounds.")
BOUNDS = {"Nucleus: Area": (18, 28), "Nucleus: Perimeter": (17, 22),
          "Nucleus: Circularity": (0.68, 0.82), "Nucleus: Eccentricity": (0.68, 0.82)}
dl = by_diag["Diffuse Large B-cell Lymphoma"]
for col, (lo, hi) in BOUNDS.items():
    xs = [r[col] for r in dl]
    print(f"   {col:22s} min {min(xs)} max {max(xs)}; cells = {lo}: "
          f"{sum(x == lo for x in xs)}, cells = {hi}: {sum(x == hi for x in xs)}, "
          f"outside [{lo}, {hi}]: {sum(x < lo or x > hi for x in xs)}")
ints = sum(float(r[c]).is_integer() for r in dl for c in MORPH[:2])
print(f"   whole-number area/perimeter cells in these rows: {ints} "
      f"(all of them equal a bound)")

# 5. repeated morphometry rows
obs("Rows whose four morphometry values repeat another row exactly.")
key = Counter(tuple(r[c] for c in MORPH) for r in rows)
dup_rows = [r for r in rows if key[tuple(r[c] for c in MORPH)] > 1]
per = Counter(r["Diagnosis"] for r in dup_rows)
print(f"   {len(dup_rows)} rows in {sum(1 for v in key.values() if v > 1)} repeated sets; by diagnosis:")
for d, n in per.items():
    print(f"      {d}: {n}")
# runs: row a+j has the same four values as row b+j for consecutive j
first_seen = {}
pairs = set()
for r in rows:
    k = tuple(r[c] for c in MORPH)
    if k in first_seen:  # pair each repeat with the first row holding these values
        pairs.add((first_seen[k], r["sheet_row"]))
    else:
        first_seen[k] = r["sheet_row"]
runs = []
for a, b in sorted(pairs, key=lambda p: (p[0] - p[1], p[0])):
    if runs and runs[-1][0] + runs[-1][2] == a and runs[-1][1] + runs[-1][2] == b:
        runs[-1][2] += 1
    else:
        runs.append([a, b, 1])
print("   repeated runs (sheet rows; later rows repeat the earlier ones):")
for a, b, n in runs:
    print(f"      rows {b}-{b + n - 1} ({byrow[b]['Diagnosis']}) = rows {a}-{a + n - 1} "
          f"({byrow[a]['Diagnosis']}), {n} rows")

# 6. column ranges by diagnosis (MALT and mantle-cell rows)
obs("Column ranges by diagnosis (perimeter and eccentricity columns of MALT and mantle-cell rows).")
for d, g in by_diag.items():
    rngs = "  ".join(f"{min(r[c] for r in g):g}-{max(r[c] for r in g):g}" for c in MORPH)
    print(f"   {d:45s} n={len(g):3d}  {rngs}")

# 7. authors' GitHub copy
obs("Copy of the table in the authors' GitHub repository (data/supplementary_table_8.xlsx).")
gh = HERE / "sources" / "github" / "data_supplementary_table_8.xlsx"
if gh.exists():
    import openpyxl
    ws = openpyxl.load_workbook(gh)["Plan1"]
    print(f"   title cell: {ws['A1'].value!r}")
    other = list(ws.iter_rows(min_row=3, values_only=True))
    n_diff = 0
    for r, o in zip(rows, other):
        mine = [r["Patient"], r["Class"], r["Diagnosis"], r["Age"], r["Sex"],
                r["Anatomical location"]] + [r[c] for c in MORPH]
        n_diff += sum(str(a) != str(b) and not (isinstance(b, (int, float)) and float(a) == float(b))
                      for a, b in zip(mine, o))
    print(f"   data rows: {len(other)} (Table S1: {len(rows)}); cells that differ: {n_diff}")
else:
    print("   sources/github/data_supplementary_table_8.xlsx not downloaded; skipped.")

