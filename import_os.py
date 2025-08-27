import os
import pandas as pd
import requests
import gzip

# Constants
URL = "https://ftp.ncbi.nlm.nih.gov/pub/clinvar/tab_delimited/variant_summary.txt.gz"
OUTPUT_GZ = "data/variant_summary.txt.gz"
OUTPUT_TXT = "data/variant_summary.txt"
PROCESSED_CSV = "data/processed_variants.csv"

# Download gzipped file
def download_file(url, output_path):
    print(f"Downloading: {url}")
    response = requests.get(url)
    with open(output_path, "wb") as f:
        f.write(response.content)

# Decompress file
def decompress_file(gz_path, output_path):
    with gzip.open(gz_path, 'rb') as f_in, open(output_path, 'wb') as f_out:
        f_out.write(f_in.read())

# Parse and clean
def process_file(txt_path, csv_path):
    df = pd.read_csv(txt_path, sep="\t", low_memory=False)
    print(f"Loaded {df.shape[0]} rows.")
    # Filter for indels (<=50bp) and SNVs
    df = df[df['Type'].str.contains('indel|single nucleotide variant', case=False, na=False)]
    df = df[df['Stop'] - df['Start'] <= 50]
    df.to_csv(csv_path, index=False)
    print(f"Saved filtered data to {csv_path}")

    # Generate stacked area plot for clinical significance by year
    import matplotlib.pyplot as plt
    import numpy as np
    import os
    from collections import defaultdict

    # Assume the current year is the latest year in the data
    df['Year'] = pd.to_datetime(df['DateLastUpdated'], errors='coerce').dt.year
    years = sorted(df['Year'].dropna().unique())
    categories = ['Benign', 'Likely benign', 'Likely pathogenic', 'Pathogenic', 'Uncertain significance']
    colors = ['#00008B', '#ADD8E6', '#FF6347', '#8B0000', '#A9A9A9']
    y_data = defaultdict(list)
    for cat in categories:
        for year in years:
            count = df[(df['Year'] == year) & (df['ClinicalSignificance'] == cat)].shape[0]
            y_data[cat].append(count)

    x = years
    y_stack = [y_data[cat] for cat in categories]
    plt.figure(figsize=(8,6))
    plt.stackplot(x, *y_stack, colors=colors, labels=categories)
    plt.legend(loc='upper left')
    plt.ylabel('Number of Variants (Millions)')
    plt.title('Clinical Significance of Variants in ClinVar')
    os.makedirs('clinvar', exist_ok=True)
    plt.savefig('clinvar/clinvar_clinical_significance_oct2024.png', dpi=1200, format='png')
    plt.close()

if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    download_file(URL, OUTPUT_GZ)
    decompress_file(OUTPUT_GZ, OUTPUT_TXT)
    process_file(OUTPUT_TXT, PROCESSED_CSV)
