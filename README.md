# TIME-Insight: Tumor Immune Microenvironment Analyzer

**Live Web App:** [https://time-insight-dashti.streamlit.app](https://time-insight-dashti.streamlit.app)

## Overview
TIME-Insight is a lightweight, interactive bioinformatics web application designed to analyze bulk RNA-seq gene expression data and classify tumors into three major Tumor Immune Microenvironment (TIME) phenotypes:
- **Inflamed**
- **Immune-Excluded**
- **Immune-Desert**

## How It Works
The app calculates:
1. **Immune Infiltration Score:** Mean expression of cytotoxic T-cell markers (`CD8A`, `GZMA`, `PRF1`).
2. **Stromal Score:** Mean expression of fibroblast/ECM markers (`ACTA2`, `FAP`, `COL1A1`).

Based on the relative balance of these scores, samples are mapped onto a 2D scatter plot and assigned an exploratory phenotype. *(Note: This tool is for research and educational demonstration; thresholds are illustrative and not intended for clinical diagnosis.)*

## Input Format
Upload a CSV file containing the columns: `Patient`, `CD8A`, `GZMA`, `PRF1`, `ACTA2`, `FAP`, `COL1A1`.

## Tech Stack
- Python
- Streamlit
- Pandas
- Matplotlib
