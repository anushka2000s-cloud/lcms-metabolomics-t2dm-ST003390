# LC-MS Serum Metabolomics Analysis of Type 2 Diabetes (`ST003390`)

## Project Aim
Identify and characterize serum metabolite alterations between newly diagnosed Type 2 Diabetes mellitus (T2DM) patients and Healthy Control subjects using targeted LC-MS/MS metabolomics data from Metabolomics Workbench study [`ST003390`](https://www.metabolomicsworkbench.org/data/DRCCMetadata.php?StudyID=ST003390), following a reproducible end-to-end data analysis workflow in Python.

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
- **Data in Git:** `data/ST003390_mwtab.txt` (~3.88 MB, under 5 MB) is committed directly for convenience and exact reproducibility; `scripts/download_data.py` can also re-download it directly from the Metabolomics Workbench REST API.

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
│   └── ST003390_mwtab.txt       # Unmodified raw mwTab file from Metabolomics Workbench
├── notebooks/
│   └── ST003390_analysis.ipynb  # Reproducible end-to-end analysis notebook
├── results/
│   ├── figures/                 # Publication-quality plots (300 dpi)
│   └── tables/                  # Statistical testing results and summary tables (CSV)
├── scripts/
│   └── download_data.py         # REST API download script for ST003390
├── .gitignore
├── LICENSE                      # MIT License
├── README.md
└── requirements.txt             # Pinned Python package versions
```

## Key Results
*Pending completion of Phases 1–6 (will be populated exclusively from executed notebook outputs).*

## Limitations
*Pending completion of Phases 1–6. Structural caveats identified during Phase 0 inspection include: absence of pooled QC/blank runs in the deposited matrices, absence of per-sample clinical covariates (age, sex, BMI, run order), exclusion of M4/M5 sub-panels due to missing control samples, and cross-sectional observational design.*
