# Analysis Summary — Metabolomics Workbench Study `ST003390`

## 1. Sample & Feature Attrition
| Stage | Samples | Features | Notes |
| :--- | :---: | :---: | :--- |
| Raw `ST003390_mwtab.txt` (6 Analysis IDs) | 300 max (100 in M4/M5) | 1,343 (1,337 unique) | Concatenated targeted LC-MS/MS panels M1–M6 |
| Panel selection (`AN005559`, `AN005560`, `AN005561`, `AN005564`) | **300** (200 Healthy Control, 100 T2DM) | **1,101** | Excluded `AN005562` (76) & `AN005563` (166): matrices contain 100 T2DM samples and **0 Healthy Controls** |
| Integrity & ID alignment check | **300** | **1,101** | 0 sample mismatches, 0 duplicates, 0 non-numeric values, 0 negatives |
| Missingness filter (`>20%` NaN threshold) | **300** | **1,101** | 0 features exceeded 20% or 50% missingness (0.00% `NaN`, 0.00% zeros) |
| QC CV filter | **300** | **1,101** | No pooled QC or blank samples deposited; 0 features removed |

## 2. Key Results
- **Unsupervised PCA (`log2` + autoscaled, 1,101 features):**
  - **PC1** explains **`30.70%`** of variance and separates T2DM from Healthy Control (Welch $t = -26.400$, $p = 1.848 \times 10^{-51}$).
  - **PC2** explains **`7.29%`** (Welch $t = 3.466$, $p = 6.724 \times 10^{-4}$); top 15 PCs cumulatively explain **`62.97%`**.
  - **Order-proxy audit:** Within Healthy Controls, numeric sample ID suffixes correlate with PC1 (Spearman $r = 0.574$, $p = 6.21 \times 10^{-19}$), driven primarily by `AN005564` lipids ($r = 0.562$).
- **Differential abundance (pre-registered `q_welch < 0.05` & `|log2FC| > 0.263`, T2DM vs Healthy Control):**
  - **`873 / 1,101`** metabolites pass `q_welch < 0.05` alone.
  - **`771 / 1,101` (`70.0%`)** pass both `q_welch < 0.05` and `|log2FC| > 0.263` (**`209` Up in T2DM**, **`562` Down in T2DM**).
  - **`758 / 771` (`98.3%`)** remain significant under Mann-Whitney *U* BH-FDR (`q_mwu < 0.05` & `|log2FC| > 0.263`).
  - **By panel:** `AN005559` (24/103: 20 up, 4 down), `AN005560` (37/98: 14 up, 23 down), `AN005561` (38/71: 28 up, 10 down), `AN005564` (672/829: 147 up, 525 down).
- **Selected classic T2DM polar markers (all Up in T2DM):** `D-Glucose` (`log2FC = +1.209`, `q = 1.30e-32`), `D-Mannose` (`+1.075`, `q = 1.36e-29`), `2-Hydroxybutyric acid` (`+0.913`, `q = 1.70e-27`), `Valine` (`+0.486`, `q = 4.94e-28`), `Leucine` (`+0.322`, `q = 4.18e-16`), `Isoleucine` (`+0.338`, `q = 1.78e-12`), `(R)-3-Hydroxyisobutyric acid` (`+0.695`, `q = 6.67e-27`).

## 3. Top 10 Significant Metabolites (Sorted by `q_welch`)
| Rank | Metabolite | Panel | `log2FC` (T2DM / HC) | Fold Change | Cohen's *d* | `q_welch` | Direction |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| 1 | `TAG (51:1-18:0)` | `AN005564` | -3.005 | 0.125 | -2.87 | `1.77e-85` | Down in T2DM |
| 2 | `TAG (52:7-16:0)` | `AN005564` | -4.814 | 0.036 | -2.82 | `1.75e-81` | Down in T2DM |
| 3 | `PC (42:6)` | `AN005564` | -3.450 | 0.091 | -3.50 | `2.50e-73` | Down in T2DM |
| 4 | `TAG (54:3-20:3)` | `AN005564` | -4.798 | 0.036 | -2.93 | `1.46e-67` | Down in T2DM |
| 5 | `TAG (53:1-17:0)` | `AN005564` | -5.294 | 0.025 | -3.03 | `6.28e-66` | Down in T2DM |
| 6 | `PC (41:6)` | `AN005564` | -4.949 | 0.032 | -4.77 | `1.63e-64` | Down in T2DM |
| 7 | `TAG (52:3-18:3)` | `AN005564` | -3.003 | 0.125 | -2.16 | `6.80e-64` | Down in T2DM |
| 8 | `TAG (50:1-14:0)` | `AN005564` | -3.379 | 0.096 | -2.41 | `9.24e-63` | Down in T2DM |
| 9 | `PC (40:5)` | `AN005564` | -2.779 | 0.146 | -3.82 | `1.55e-61` | Down in T2DM |
| 10 | `TAG (54:5-22:5)` | `AN005564` | -4.807 | 0.036 | -2.47 | `1.55e-61` | Down in T2DM |

## 4. Analysis Choices & Rationale
| Step | Method Chosen | Why This Method? |
| :--- | :--- | :--- |
| Panel filtering | Keep `AN005559`, `AN005560`, `AN005561`, `AN005564`; drop `AN005562`/`AN005563` | Deposited `AN005562`/`AN005563` matrices lack all 200 Healthy Controls, making case-control comparison impossible. |
| Missingness & imputation | Pre-defined `>20%` missingness filter; half-minimum LOD rule | Standard LC-MS guard against unreliable features; audit confirmed 0% missingness and 0% zeros, so 0 features were removed/imputed. |
| Sample-wise normalisation | **Omitted** (no TIC/PQN) | Data are already IS-calibrated concentrations in mixed units (`ng/mL` vs `µM`); sample-sum scaling across mixed units would distort biology. |
| Transformation | `log2(x)` (no pseudocount) | All values are strictly `> 0`; reduces median feature skewness from `2.5337` to `-0.2638` and yields `log2FC` directly on difference. |
| Multivariate scaling | Per-metabolite autoscaling (`StandardScaler`) | Ensures PCA and heatmaps weight all 1,101 metabolites equally regardless of unit (`ng/mL` vs `µM`) or abundance range. |
| Exploratory clustering | PCA (`n_components=15`, `random_state=42`) + sample Pearson correlation | Unsupervised check for group separation, subgroups, and sample-order proxy drift (`Spearman r` vs ID number). |
| Hypothesis test | Welch's *t*-test + Mann-Whitney *U* sensitivity check | `46.5%` of metabolites fail Levene's equal-variance test and ~60% fail Shapiro-Wilk normality; Welch handles unequal variances/sizes (`100` vs `200`), and MWU confirms rank-based robustness (`98.3%` overlap). |
| Multiple testing & thresholds | Benjamini-Hochberg FDR across all 1,101 features; `q < 0.05` & `|log2FC| > 0.263` | Controls false discovery rate across 1,101 tests; thresholds pre-registered in Phase 0 and held fixed. |
