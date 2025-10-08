# ClinVar Variant Clinical Significance Classifications (2015-Present)

This repository contains an automated pipeline for downloading, processing, and visualizing ClinVar variant data to track trends in clinical significance classifications over time. 

The page routinely updates so we can view the growth of variant classifications over the history of the database, from 2015 to the latest data release.

## Overview

ClinVar is a public database that aggregates information about genomic variation and its relationship to human health. 

![ClinVar Variants by Clinical Significance](clinvar_clinical_significance_oct2024.png)

## Key Findings

### Dramatic Growth in Variant Submissions
- **44.1x increase** from 2015 (144,827 variants) to 2025 (6,382,405 variants)
- Exponential growth pattern reflects the rapid expansion of clinical genetic testing
- Total dataset spans **11 years** with over **22 million variant classifications**

### Clinical Significance Categories
The chart shows five main clinical significance classifications:

- **Benign** (Blue): Variants with sufficient evidence of no clinical significance (likely benign have moderate evidence)
- **Pathogenic** (Red): Variants with sufficient evidence of clinical significance (likely pathogenic have moderate evidence)
- **Uncertain Significance (VUS)** (Gray): Variants with insufficient or conflicting evidence

[ACMG/AMP guidelines](https://www.acmg.net/)

### Variants of Uncertain Significance Dominate
The gray area representing VUS (Variants of Uncertain Significance) is the largest category across all years. It is also the **fastest growing** segment of submissions. This provides a fundamental challenge in clinical interpretation of genetic variants and realizing the promise of precisioin medicine.

## Data Filtering
- **Included**: Single nucleotide variants (SNVs) and small (<50bp) insertions/deletions (indels)
- **Excluded**: Large structural variants, copy number variants, and other complex genomic alterations

## Data Source
- **Database**: [ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/) (NCBI)
- **Time period**: October snapshots from 2015-2025
- **Update frequency**: Monthly (automated via GitHub Actions)

## Usage

### Running the Analysis
```bash
# Download historical data
python import_os.py --historical

# Generate the chart
python generate_chart_optimized.py
```

## Data Availability

All ClinVar data used in this analysis is publicly available from:
- **Current data**: https://ftp.ncbi.nlm.nih.gov/pub/clinvar/tab_delimited/
- **Historical data**: https://ftp.ncbi.nlm.nih.gov/pub/clinvar/tab_delimited/archive/

## Citation

If you use this analysis or visualization, please cite:
- **ClinVar Database**: Landrum MJ, et al. ClinVar: improvements to accessing data. Nucleic Acids Res. 2020.
- **This Analysis**: In acknowledgements