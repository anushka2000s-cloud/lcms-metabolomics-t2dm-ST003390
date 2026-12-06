# LC-MS Serum Metabolomics Analysis of Type 2 Diabetes (`ST003390`)

## Project Aim
Identify and characterize fasting serum metabolite alterations between newly diagnosed Type 2 Diabetes mellitus (T2DM) patients (`n = 100`) and Healthy Control subjects (`n = 200`) using targeted LC-MS/MS metabolomics data from Metabolomics Workbench study [`ST003390`](https://www.metabolomicsworkbench.org/data/DRCCMetadata.php?StudyID=ST003390), implemented in a fully reproducible Python workflow.

## Dataset
- **Source:** [Metabolomics Workbench — Study `ST003390`](https://www.metabolomicsworkbench.org/data/DRCCMetadata.php?StudyID=ST003390) (`PROJECT_ID: PR002101`)
- **Organism & Matrix:** *Homo sapiens*, fasting blood serum
- **Platform:** Targeted LC-MS/MS (Shimadzu 20AD UHPLC + ABI Sciex 5500 QTrap, scheduled MRM with polarity switching), quantified against isotopically labelled internal standards (`ng/mL` for M1–M3, `µM` for M6)
- **Analyses Included (`n = 300` samples: 200 Healthy Control, 100 T2DM; 1,101 unique named metabolites):**
  - `AN005559` (M1): Amino acids & nucleosides (HILIC, 103 metabolites, `ng/ml`)
  - `AN005560` (M2): Bile acids & fatty acids (RP, 98 metabolites, `ng/mL`)
  - `AN005561` (M3): Organic acids & carbohydrate derivatives (RP, 71 metabolites, `ng/mL`)
  - `AN005564` (M6): Other lipids (RP, 829 metabolites, `uM`)
- **Analyses Excluded:** `AN005562` (M4, 76 bacteria-derived metabolites) and `AN005563` (M5, 166 acylcarnitines & lysophospholipids) contain only the 100 T2DM samples and zero Healthy Control samples in the deposited matrices, so they cannot be used for a T2DM vs Healthy Control comparison.
- **Data in Git:** `data/ST003390_mwtab.txt` (~3.97 MB, under 5 MB) is committed directly for convenience and exact reproducibility; `scripts/download_data.py` can also re-download it directly from the Metabolomics Workbench REST API.

## How to Reproduce
```bash
# 1. Clone the repository and enter the project directory
cd ST003390_metabolomics

# 2. Create and activate a Python 3.11 virtual environment
python3.11 -m venv .venv
source .venv/bin/activate

# 3. Install pinned dependencies
pip install -r requirements.txt

# 4. (Optional) Re-download the raw mwTab file from Metabolomics Workbench
python scripts/download_data.py

# 5. Execute the analysis notebook top-to-bottom
jupyter nbconvert --to notebook --execute --inplace notebooks/ST003390_analysis.ipynb
```

## Folder Structure
```text
ST003390_metabolomics/
├── data/
│   └── ST003390_mwtab.txt                 # Unmodified raw mwTab file from Metabolomics Workbench
├── notebooks/
│   └── ST003390_analysis.ipynb            # Reproducible end-to-end analysis notebook
├── results/
│   ├── figures/                           # Publication-quality plots (300 dpi PNG)
│   └── tables/
│       ├── missingness_summary.csv
│       ├── ST003390_differential_metabolites.csv
│       └── metabolite_class_summary.csv
├── scripts/
│   └── download_data.py                   # REST API download script for ST003390
├── .gitignore
├── LICENSE                                # MIT License
├── README.md
├── summary.md                             # Detailed methods & findings summary
└── requirements.txt                       # Pinned Python package versions
```

## Key Results
- **Data Completeness & Preprocessing:** All 300 samples and 1,101 metabolites had **0.00% missing values (`NaN`) and 0.00% zeros**. $\log_2$ transformation reduced median feature skewness from `2.5337` to `-0.2638`.
- **Exploratory PCA:** **PC1 (`30.70%` variance)** strongly separated T2DM from Healthy Control (Welch $t = -26.400$, $p = 1.848 \times 10^{-51}$); **PC2** explained `7.29%`, and the top 15 PCs explained `62.97%`.
- **Differential Metabolites (`q_welch < 0.05` & `|log2FC| > 0.263`):** **771 / 1,101 metabolites (70.0%)** were significant (**209 Up in T2DM**, **562 Down in T2DM**), with **98.3% (758/771)** concordance under Mann-Whitney *U* BH-FDR sensitivity testing.
- **Biochemical Signatures:**
  - **Elevated in T2DM:** Hexoses (`D-Glucose` $\log_2\text{FC} = +1.209$, $q = 1.30 \times 10^{-32}$; `D-Mannose` $+1.075$, $q = 1.36 \times 10^{-29}$), `2-Hydroxybutyric acid` ($+0.913$, $q = 1.70 \times 10^{-27}$), all three branched-chain amino acids (`Valine` $+0.486$, `Isoleucine` $+0.338$, `Leucine` $+0.322$) and catabolite `(R)-3-Hydroxyisobutyric acid` ($+0.695$), plus most significant `DAG`s (`45/50`) and `Sphingolipids & Ceramides` (`44/80`).
  - **Reduced in T2DM:** Most significant `TAG`s (`388/395`, e.g. `TAG (51:1-18:0)` $\log_2\text{FC} = -3.005$, $q = 1.77 \times 10^{-85}$), `Sterols & Cholesteryl Esters` (`17/17`), and `PC`/`PE` lipids (`78/102`).

## Limitations
- **Missing clinical covariates:** Per-sample age, sex, BMI, HbA1c, and medication records are not available in `ST003390`, preventing covariate-adjusted regression.
- **No pooled QC / run-order metadata & ID-order drift:** No pooled QCs or injection timestamps were deposited; numeric sample IDs correlate with lipid PC1 within Healthy Controls (Spearman $r = 0.574$, $p = 6.21 \times 10^{-19}$).
- **Hyperlipidemia exclusion & LOD floor banding:** Study exclusion of prior hyperlipidemia/metabolic syndrome and near-LOD floor clustering in top T2DM `TAG` species (`~0.0004–0.001 µM`) may explain the unexpectedly lower `TAG`/`CE` levels in T2DM.
- **Excluded panels & single-cohort scope:** `AN005562` and `AN005563` lacked control samples; cross-sectional design (`n = 300`, single center, no external validation) establishes association, not causation.
