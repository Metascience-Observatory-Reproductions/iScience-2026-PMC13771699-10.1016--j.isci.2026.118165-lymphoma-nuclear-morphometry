# Reproducing data in "When artificial intelligence falls short: Multimodal analysis improves head and neck lymphoma classification" with a random number generator

**Summary**

- In Table S1 ("Dataset used in this study", `mmc2.xlsx`), the four nuclear morphometry columns
  (area, perimeter, circularity, eccentricity) of all 165 Diffuse Large B-cell Lymphoma rows and
  all 13 High-grade B-cell Lymphoma rows equal NumPy output: **712 of 712 cells** reproduced.
- The recipe is one program: `np.random.seed(42)`, 248 normal draws not found in the table, then
  `np.clip(np.random.normal(mean, sd, 165), low, high)` for each column in turn, rounded to 3
  decimals. The 13 High-grade B-cell rows repeat the values of Diffuse Large B-cell rows 148-160.
- The paper presents these columns as nuclear measurements made with CellViT++ on whole-slide
  images. The only mention of synthetic data concerns example files for the code.
- The mean and range of each morphometry column that the Results report for aggressive B-cell
  lymphomas (278 cases, which include the 178 reproduced rows) equal the values recomputed from
  Table S1.

**Paper.** de Souza L. L., Chen Z., López de Cáceres C. V. B., et al. (28 authors, senior author
S. A. Khurram). "When artificial intelligence falls short: Multimodal analysis improves head and
neck lymphoma classification." *iScience* 2026; 29(11): 118165.
[doi:10.1016/j.isci.2026.118165](https://doi.org/10.1016/j.isci.2026.118165) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13771699).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article at
   [doi:10.1016/j.isci.2026.118165](https://doi.org/10.1016/j.isci.2026.118165) (or
   [Europe PMC](https://europepmc.org/article/PMC/PMC13771699)) and download the supplementary
   file "Table S1. Dataset used in this study" (`mmc2.xlsx`). In sheet `Plan1`, the matched
   cells are columns G-J ("Nucleus: Area", "Nucleus: Perimeter", "Nucleus: Circularity",
   "Nucleus: Eccentricity"), rows 47-211 (Diffuse Large B-cell Lymphoma, patients 45-209) and
   rows 212-224 (High-grade B-cell Lymphoma, patients 210-222), i.e. cells G47:J224.
   `table_s1.csv` in this repository is a transcription of the whole sheet (all 610 rows), with a
   `sheet_row` column giving each row's spreadsheet row number.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/iScience-2026-PMC13771699-10.1016--j.isci.2026.118165-lymphoma-nuclear-morphometry.git
   cd iScience-2026-PMC13771699-10.1016--j.isci.2026.118165-lymphoma-nuclear-morphometry
   ```
3. **Install.** Python 3 and NumPy. The replay uses NumPy's legacy `RandomState` (what
   `np.random.seed` and `np.random.normal` use), whose stream has not changed between NumPy
   versions.
   ```
   pip install -r requirements.txt
   ```
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Table S1 (mmc2.xlsx, sheet Plan1): NumPy RandomState(42), normal draws 248-907, clipped
     area          178 of 178 cells reproduced
     perimeter     178 of 178 cells reproduced
     circularity   178 of 178 cells reproduced
     eccentricity  178 of 178 cells reproduced
     Diffuse Large B-cell Lymphoma: 660 of 660 cells reproduced
     High-grade B-cell Lymphoma: 52 of 52 cells reproduced
   712 of 712 cells reproduced at the printed precision (3 decimals).
   ```
   Success is the last line `712 of 712 ...` and exit status 0. It writes `compare.csv` with the
   published value, the exact generated value and their difference for every compared cell.
5. **Check it by hand, without this repository's code.** In a plain Python session:
   ```python
   import numpy as np
   np.random.seed(42)
   np.random.normal(size=248)
   area = np.clip(np.random.normal(23.5, 2.5, 165), 18, 28)
   print(np.round(area[:5], 3))
   ```
   prints `[27.914 24.512 20.348 25.795 28.   ]`. These are cells G47, G48, G49, G50 and G51 of
   sheet `Plan1` ("Nucleus: Area" of patients 45-49): 27.914, 24.512, 20.348, 25.795 and 28.

## Table S1

Table S1 is the supplementary spreadsheet `mmc2.xlsx`, captioned "Table S1. Dataset used in this
study" (Supplemental information). It has one row per patient (610 rows): patient number, class,
diagnosis, age, sex, anatomical location, and the four columns "Nucleus: Area", "Nucleus:
Perimeter", "Nucleus: Circularity" and "Nucleus: Eccentricity".

What the paper says about these columns:

- Methods (Nuclear segmentation and morphometric analysis): "Nuclear segmentation was performed
  using CellViT++, a vision transformer–based framework for instance-level segmentation in
  histopathology." and "From these masks, quantitative morphometric features were systematically
  computed, including nuclear area, perimeter, eccentricity, and circularity."
- Results (Nuclear segmentation and morphometry extraction): "The aggressive B cell lymphomas
  demonstrated a mean nuclear area of 23.83 (range: 17.70–30.00) and a perimeter of 19.69 (range:
  16.50–22.47), with mean circularity of 0.752 (range: 0.639–0.872) and eccentricity of 0.742
  (range: 0.650–0.821)." The paragraph ends with a reference to Table S1.
- Methods: the multimodal model's input included "nuclear morphometric features (area,
  perimeter, circularity and eccentricity) and clinicopathological variables, including age,
  sex, and anatomical location".
- Data and code availability: "Due to ethical restrictions, institutional agreements, and
  patient confidentiality regulations, the original whole-slide image datasets cannot be made
  publicly available. However, to support transparency and reproducibility, synthetic example
  data and representative directory structures have been provided." This sentence follows the
  statement about the whole-slide images and concerns the code repository's example files; it
  does not refer to Table S1.

The paper's only mention of a seed is for a projection plot: "UMAP (15 neighbors, minimum
distance = 0.1, cosine metric, random seed = 42)" (Methods).

## Finding

```python
import numpy as np

N_DLBCL = 165     # Diffuse Large B-cell Lymphoma, sheet rows 47-211

np.random.seed(42)

# Draws 0-247: no cell of Table S1 was found to use them
np.random.normal(size=248)

# "Nucleus: Area", DLBCL rows 47-211: draws 248-412
area = np.clip(np.random.normal(23.5, 2.5, N_DLBCL), 18, 28)

# "Nucleus: Perimeter", DLBCL rows 47-211: draws 413-577
perimeter = np.clip(np.random.normal(19.8, 1.2, N_DLBCL), 17, 22)

# "Nucleus: Circularity", DLBCL rows 47-211: draws 578-742
circularity = np.clip(np.random.normal(0.74, 0.03, N_DLBCL), 0.68, 0.82)

# "Nucleus: Eccentricity", DLBCL rows 47-211: draws 743-907
eccentricity = np.clip(np.random.normal(0.75, 0.04, N_DLBCL), 0.68, 0.82)

# Table S1 prints 3 decimals
dlbcl = np.round(np.column_stack([area, perimeter, circularity, eccentricity]), 3)

# High-grade B-cell Lymphoma, sheet rows 212-224: the same values as DLBCL rows 148-160
# (DLBCL row 148 is generated row 148 - 47 = 101)
hgbl = dlbcl[101:114]

table = np.vstack([dlbcl, hgbl])    # sheet rows 47-224, columns G-J
np.savetxt("morphometry_rows_47_224.csv", table, fmt="%.3f", delimiter=",",
           header="Nucleus: Area,Nucleus: Perimeter,Nucleus: Circularity,Nucleus: Eccentricity",
           comments="")
```

- **Distributions.** Each column is normal with a round mean and standard deviation (area 23.5 ±
  2.5, perimeter 19.8 ± 1.2, circularity 0.74 ± 0.03, eccentricity 0.75 ± 0.04), cut off at round
  bounds with `np.clip`. Cells that fall outside a bound are printed as the bound itself: 1 area
  cell is 18 and 7 are 28, 1 perimeter cell is 17 and 5 are 22, 4 circularity cells are 0.68 and
  11 eccentricity cells are 0.82 (`checks.py`, observation 4). The circularity upper bound and the
  eccentricity lower bound are never reached, so their values (0.82 and 0.68 here) are not fixed
  by the data.
- **Stream positions.** One seed, one pass: 248 draws not found in the table, then 165 draws per
  column in the order area, perimeter, circularity, eccentricity (draws 248-907).
- **Repeated rows.** The 13 High-grade B-cell Lymphoma rows take no draws of their own: their
  four morphometry values are those of Diffuse Large B-cell rows 148-160 (52 of 52 cells equal),
  while their age, sex and site differ (`checks.py`, observation 3).
- **No disclosure.** The paper does not say that any Table S1 values were simulated.
- To run and check it, see "How to reproduce".

## Published vs generated values

First and last rows of each part (generated values rounded to 3 decimals as printed). The table
prints trailing zeros dropped (0.75 for 0.750). All 178 rows are in `compare.csv`.

<table>
<tr><th rowspan="2">Sheet row</th><th rowspan="2">Patient</th><th rowspan="2">Diagnosis</th><th rowspan="2">Draw (area)</th><th colspan="2">Nucleus: Area</th><th colspan="2">Nucleus: Perimeter</th><th colspan="2">Nucleus: Circularity</th><th colspan="2">Nucleus: Eccentricity</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>47</td><td>45</td><td>Diffuse Large B-cell</td><td>248</td><td>27.914</td><td>27.914</td><td>21.333</td><td>21.333</td><td>0.696</td><td>0.696</td><td>0.751</td><td>0.751</td></tr>
<tr><td>48</td><td>46</td><td>Diffuse Large B-cell</td><td>249</td><td>24.512</td><td>24.512</td><td>20.199</td><td>20.199</td><td>0.774</td><td>0.774</td><td>0.771</td><td>0.771</td></tr>
<tr><td>49</td><td>47</td><td>Diffuse Large B-cell</td><td>250</td><td>20.348</td><td>20.348</td><td>18.902</td><td>18.902</td><td>0.75</td><td>0.750</td><td>0.721</td><td>0.721</td></tr>
<tr><td>50</td><td>48</td><td>Diffuse Large B-cell</td><td>251</td><td>25.795</td><td>25.795</td><td>21.661</td><td>21.661</td><td>0.728</td><td>0.728</td><td>0.757</td><td>0.757</td></tr>
<tr><td>51</td><td>49</td><td>Diffuse Large B-cell</td><td>252</td><td>28</td><td>28.000</td><td>19.939</td><td>19.939</td><td>0.759</td><td>0.759</td><td>0.72</td><td>0.720</td></tr>
<tr><td colspan="12">&#8942;</td></tr>
<tr><td>209</td><td>207</td><td>Diffuse Large B-cell</td><td>410</td><td>25.279</td><td>25.279</td><td>17.147</td><td>17.147</td><td>0.685</td><td>0.685</td><td>0.752</td><td>0.752</td></tr>
<tr><td>210</td><td>208</td><td>Diffuse Large B-cell</td><td>411</td><td>20.688</td><td>20.688</td><td>20.083</td><td>20.083</td><td>0.702</td><td>0.702</td><td>0.696</td><td>0.696</td></tr>
<tr><td>211</td><td>209</td><td>Diffuse Large B-cell</td><td>412</td><td>19.665</td><td>19.665</td><td>20.725</td><td>20.725</td><td>0.721</td><td>0.721</td><td>0.78</td><td>0.780</td></tr>
<tr><td colspan="12">&#8942;</td></tr>
<tr><td>212</td><td>210</td><td>High-grade B-cell</td><td>349</td><td>22.966</td><td>22.966</td><td>19.108</td><td>19.108</td><td>0.778</td><td>0.778</td><td>0.757</td><td>0.757</td></tr>
<tr><td>213</td><td>211</td><td>High-grade B-cell</td><td>350</td><td>24.277</td><td>24.277</td><td>20.706</td><td>20.706</td><td>0.762</td><td>0.762</td><td>0.77</td><td>0.770</td></tr>
<tr><td colspan="12">&#8942;</td></tr>
<tr><td>223</td><td>221</td><td>High-grade B-cell</td><td>360</td><td>24.798</td><td>24.798</td><td>17.634</td><td>17.634</td><td>0.729</td><td>0.729</td><td>0.727</td><td>0.727</td></tr>
<tr><td>224</td><td>222</td><td>High-grade B-cell</td><td>361</td><td>27.332</td><td>27.332</td><td>17.847</td><td>17.847</td><td>0.775</td><td>0.775</td><td>0.717</td><td>0.717</td></tr>
</table>

Cell G51 (28) is an area draw of 28.805 held at the upper bound of 28 (`compare.csv`).

## Supporting observations

From `python checks.py`:

1. **Case counts.** Table S1 has 610 rows, as the Summary states ("610 cases"), and its count per
   diagnosis equals the "Total of cases" row of Table S3. By class it has 278 aggressive B-cell,
   112 indolent/small B-cell, 71 NK/T-cell and 149 reactive cases; the Results ("Cohort") give
   278, 128, 86 and 170, which sum to 662.
2. **Reported summaries.** For aggressive B-cell lymphomas every figure in the Results (n = 278,
   mean age 46.13, range 1-89, and the mean, minimum and maximum of all four morphometry columns)
   agrees with Table S1. For the other three classes the age ranges agree but most means and
   several ranges do not; for example, reactive lesions: area mean 20.17 in the table and 20.58 in
   the text, circularity mean 0.805 and 0.812; NK/T-cell eccentricity minimum 0.71 and 0.728.
3. **High-grade rows.** The morphometry of High-grade B-cell rows 212-224 equals that of Diffuse
   Large B-cell rows 148-160 in 52 of 52 cells; age, sex and site agree in 14 of 39 cells.
4. **Bounds.** Every one of the 14 whole-number area or perimeter cells among the Diffuse Large
   B-cell rows is at a clip bound (18, 28, 17 or 22), and no cell lies outside the bounds.
5. **Other repeated rows.** 76 rows repeat the four morphometry values of an earlier row in runs:
   reactive follicular hyperplasia rows 464-489 = lymphoblastic lymphoma rows 225-250 (26 rows);
   MALT rows 350-369 = rows 330-349 (20 rows) and row 370 = row 330; NK/T rows 452-463 = rows
   411-422 (12 rows); mantle-cell rows 389-392 = rows 371-374 (4 rows); and the 13 High-grade rows.
6. **Column ranges.** In the MALT and mantle-cell rows the "Nucleus: Perimeter" column holds
   values from 0.674 to 0.844 (other diagnoses: 15.2 to 22.5), and "Nucleus: Eccentricity" goes
   down to 0.14 and 0.046 (other diagnoses: 0.636 or more). These rows give the indolent class a
   perimeter mean of 8.56 in the table against 18.37 in the text.
7. **Authors' code repository.** The paper's GitHub repository
   (`lucas-lacerda-de-souza/Classification-LYMPHOMA`) contains `data/supplementary_table_8.xlsx`,
   titled "Supplementary Table 8. Dataset used in this study." Its 610 data rows equal Table S1
   cell for cell (0 differences; the check runs only if that file has been downloaded to
   `sources/github/`).

## Earlier version: the authors' GitHub repository

The repository's `data/README` lists the file as "Supplementary Table 8. Clinicopathological and
morphometric dataset used in this study." under "Supplementary Data", described as "supporting
datasets and metadata used for multimodal analysis, clinicopathological integration, and model
evaluation". Its statement about synthetic material reads "Therefore, only synthetic or
representative examples of patches, masks, and directory structures are provided." The
repository's main README describes the `DATA/` folder as "Synthetic example data and directory
structures". The table is identical to Table S1 (observation 7); the commit that renamed it to
its current name is dated 25 May 2026.

No figure of the paper plots the Table S1 values directly (Figures 1-6 show training curves,
ROC curves, confusion matrices and UMAP projections; Figure 7 shows SHAP values), so there is no
figure comparison.

## Not explained

- **Draws 0-247.** The 248 normal draws before the area column match no cell of Table S1 under
  the four column recipes (only chance-level coincidences for the coarse 3-decimal circularity
  and eccentricity values). They may have been used for other variables or other rows.
- **The other 432 rows.** Burkitt, lymphoblastic, plasmablastic, follicular, MALT, mantle-cell,
  NK/T-cell and reactive rows are not reproduced. A CPU screen of each diagnosis's age and four
  morphometry columns against every generator and seed of the detector's main index found no
  match; the Diffuse Large B-cell and High-grade B-cell files, screened the same way as positive
  controls, were found (outputs in `screen/`). The Burkitt rows print 2 decimals, the others 3.
- **Age, sex and site.** The age column of each diagnosis was in the same screen and matched no
  generator; sex and site were not tested.
- Why the MALT and mantle-cell perimeter and eccentricity columns hold values on a different
  scale (observation 6), and why runs of rows repeat (observation 5).

## Open checks

- Whether the 248 draws before the area column produced other values of this study (for example
  the clinical columns of these rows, or a file not published).
- Whether the authors' Zenodo archive (doi:10.5281/zenodo.20383882) holds code or data that
  produce Table S1; it was not examined.
- Table S2 (`mmc3.xlsx`, a literature review) was not screened.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-20).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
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
| F1B1 | mmc2.xlsx [Plan1], column 'Nucleus: Circularity' (I47:I114) | `np.random.seed(42)`, then `np.random.normal(0.74, 0.03, 646)` | — | 578–645 | 68 of 68 |
| F1B2 | mmc2.xlsx [Plan1], column 'Nucleus: Eccentricity' (J74:J125) | `np.random.seed(42)`, then `np.random.normal(0.75, 0.04, 822)` | — | 770–821 | 52 of 52 |
| F1B3 | mmc2.xlsx [Plan1], column 'Nucleus: Area' (G123:G172) | `np.random.seed(42)`, then `np.random.normal(23.5, 2.5, 374)` | — | 324–373 | 50 of 50 |
| F1B4 | mmc2.xlsx [Plan1], column 'Nucleus: Perimeter' (H136:H177) | `np.random.seed(42)`, then `np.random.normal(19.8, 1.2, 544)` | — | 502–543 | 42 of 42 |
| F1B5 | mmc2.xlsx [Plan1], column 'Nucleus: Perimeter' (H55:H93) | `np.random.seed(42)`, then `np.random.normal(19.8, 1.2, 460)` | — | 421–459 | 39 of 39 |
| F1B6 | mmc2.xlsx [Plan1], column 'Nucleus: Area' (G84:G121) | `np.random.seed(42)`, then `np.random.normal(23.5, 2.5, 323)` | — | 285–322 | 38 of 38 |
| F1B7 | mmc2.xlsx [Plan1], column 'Nucleus: Circularity' (I141:I176) | `np.random.seed(42)`, then `np.random.normal(0.74, 0.03, 708)` | — | 672–707 | 36 of 36 |
| F1B8 | mmc2.xlsx [Plan1], column 'Nucleus: Circularity' (I178:I211) | `np.random.seed(42)`, then `np.random.normal(0.74, 0.03, 743)` | — | 709–742 | 34 of 34 |
| F1B9 | mmc2.xlsx [Plan1], column 'Nucleus: Eccentricity' (J127:J150) | `np.random.seed(42)`, then `np.random.normal(0.75, 0.04, 847)` | — | 823–846 | 24 of 24 |
| F1B10 | mmc2.xlsx [Plan1], column 'Nucleus: Perimeter' (H113:H134) | `np.random.seed(42)`, then `np.random.normal(19.8, 1.2, 501)` | — | 479–500 | 22 of 22 |
| F1B11 | mmc2.xlsx [Plan1], column 'Nucleus: Eccentricity' (J190:J211) | `np.random.seed(42)`, then `np.random.normal(0.75, 0.04, 908)` | — | 886–907 | 22 of 22 |
| F1B12 | mmc2.xlsx [Plan1], column 'Nucleus: Area' (G62:G82) | `np.random.seed(42)`, then `np.random.normal(23.5, 2.5, 284)` | — | 263–283 | 21 of 21 |
| F1B13 | mmc2.xlsx [Plan1], column 'Nucleus: Circularity' (I116:I136) | `np.random.seed(42)`, then `np.random.normal(0.74, 0.03, 668)` | — | 647–667 | 21 of 21 |
| F1B14 | mmc2.xlsx [Plan1], column 'Nucleus: Area' (G193:G211) | `np.random.seed(42)`, then `np.random.normal(23.5, 2.5, 413)` | — | 394–412 | 19 of 19 |
| F1B15 | mmc2.xlsx [Plan1], column 'Nucleus: Perimeter' (H95:H111) | `np.random.seed(42)`, then `np.random.normal(19.8, 1.2, 478)` | — | 461–477 | 17 of 17 |
| F1B16 | mmc2.xlsx [Plan1], column 'Nucleus: Perimeter' (H179:H194) | `np.random.seed(42)`, then `np.random.normal(19.8, 1.2, 561)` | — | 545–560 | 16 of 16 |
| F1B17 | mmc2.xlsx [Plan1], column 'Nucleus: Perimeter' (H196:H211) | `np.random.seed(42)`, then `np.random.normal(19.8, 1.2, 578)` | — | 562–577 | 16 of 16 |
| F1B18 | mmc2.xlsx [Plan1], column 'Nucleus: Eccentricity' (J152:J166) | `np.random.seed(42)`, then `np.random.normal(0.75, 0.04, 863)` | — | 848–862 | 15 of 15 |
| F1B19 | mmc2.xlsx [Plan1], column 'Nucleus: Area' (G212:G224) | `np.random.seed(42)`, then `np.random.normal(23.5, 2.5, 362)` | — | 349–361 | 13 of 13 |
| F1B20 | mmc2.xlsx [Plan1], column 'Nucleus: Perimeter' (H212:H224) | `np.random.seed(42)`, then `np.random.normal(19.8, 1.2, 527)` | — | 514–526 | 13 of 13 |
| F1B21 | mmc2.xlsx [Plan1], column 'Nucleus: Area' (G52:G60) | `np.random.seed(42)`, then `np.random.normal(23.5, 2.5, 262)` | — | 253–261 | 9 of 9 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this description |
| `table_s1.csv` | Table S1 (`mmc2.xlsx`, sheet `Plan1`), all 610 rows, with spreadsheet row numbers |
| `replay.py` | regenerates the 178 rows with NumPy and compares all 712 cells; writes `compare.csv` |
| `compare.csv` | published, generated and diff for each compared cell |
| `checks.py` | consistency checks that need no generator (observations 1-7) |
| `screen/` | `rngdetect screen` inputs and outputs for each diagnosis group |
| `requirements.txt` | `numpy` (`checks.py` observation 7 also uses `openpyxl` if the GitHub file is present) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Acknowledgements). "This work was supported by São Paulo State Research Foundation (FAPESP #2022/03123-5 and #2023/11058-1), Minas Gerais State Research Foundation (FAPEMIG), the Brazilian Ministry of Health (MS) through the National Program for Genomics and Precision Health–Genomas Brasil, and the National Council for Scientific and Technological Development (CNPq) (grant nos. 406947/2023-6 and 443992/2023-1). The funder played no role in study design, data collection, analysis and interpretation of data, or the writing of this manuscript. […] We would like to acknowledge the University of Sheffield Institutional Open Access Fund for their support."
