#!/usr/bin/env python3
"""
ClinVar Stacked Area Chart Generator
Processes ClinVar variant data from 2015-2025 and creates a stacked area chart
showing clinical significance trends over time.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
from collections import defaultdict

# Ensure we're in the correct directory
os.chdir(Path(__file__).parent)

# Configuration
DATA_DIR = "data"
OUTPUT_DIR = "."
YEARS = list(range(2015, 2026))  # 2015-2025

# Color scheme from CLAUDE.md requirements
COLORS = {
    'Pathogenic': '#d62728',        # Red
    'Likely pathogenic': '#ff7f0e', # Orange
    'Uncertain significance': '#ffd700',  # Yellow (VUS)
    'Likely benign': '#17becf',     # Light Blue
    'Benign': '#2ca02c',           # Green
    'Other': '#7f7f7f'             # Gray
}

def load_and_filter_data(year):
    """Load and filter ClinVar data for a specific year"""
    filename = f"variant_summary_{year}-10.txt"
    filepath = Path(DATA_DIR) / filename

    if not filepath.exists():
        print(f"Warning: {filepath} not found, skipping {year}")
        return None

    print(f"Processing {year} data...")

    # Load only required columns for memory efficiency
    try:
        df = pd.read_csv(filepath, sep='\t', usecols=['Type', 'ClinicalSignificance', 'Stop', 'Start'], low_memory=False)
        print(f"  Loaded {len(df):,} rows")

        # Filter for indels and SNVs
        df = df[df['Type'].str.contains('indel|single nucleotide variant', case=False, na=False)]
        print(f"  After type filter: {len(df):,} rows")

        # Filter out variants > 50bp
        df = df[df['Stop'] - df['Start'] <= 50]
        print(f"  After size filter: {len(df):,} rows")

        return df

    except Exception as e:
        print(f"Error processing {year}: {e}")
        return None

def count_clinical_significance(df, categories):
    """Count variants by clinical significance category"""
    if df is None:
        return {cat: 0 for cat in categories}

    counts = {}
    for category in categories:
        counts[category] = df['ClinicalSignificance'].eq(category).sum()

    return counts

def create_stacked_area_chart(data_dict, output_filename):
    """Create and save the stacked area chart"""

    # Prepare data for plotting
    years = sorted(data_dict.keys())
    categories = ['Benign', 'Likely benign', 'Likely pathogenic', 'Pathogenic', 'Uncertain significance']

    # Organize data by category
    y_data = {cat: [] for cat in categories}

    for year in years:
        year_data = data_dict[year]
        for cat in categories:
            y_data[cat].append(year_data.get(cat, 0))

    # Convert to arrays for stackplot
    y_arrays = [y_data[cat] for cat in categories]

    # Create the plot
    plt.figure(figsize=(12, 6))

    # Use colors from configuration
    plot_colors = [COLORS.get(cat, COLORS['Other']) for cat in categories]

    plt.stackplot(years, *y_arrays, colors=plot_colors, labels=categories, alpha=0.8)

    # Formatting
    plt.legend(loc='upper left', frameon=True, fancybox=True, shadow=True)
    plt.xlabel('Year', fontsize=12)
    plt.ylabel('Number of Variants', fontsize=12)
    plt.title('ClinVar Variants by Clinical Significance (2015-2025)', fontsize=14, fontweight='bold')

    # Format y-axis to show values in millions if appropriate
    ax = plt.gca()
    max_val = max([sum(y_data[cat][i] for cat in categories) for i in range(len(years))])
    if max_val > 1000000:
        ax.ticklabel_format(style='scientific', axis='y', scilimits=(6,6))
        plt.ylabel('Number of Variants (Millions)', fontsize=12)

    # Improve x-axis
    plt.xticks(years, rotation=45)

    # Grid for better readability
    plt.grid(True, alpha=0.3)

    # Tight layout
    plt.tight_layout()

    # Save high-resolution image
    plt.savefig(output_filename, dpi=300, format='png', bbox_inches='tight')
    print(f"Chart saved as: {output_filename}")

    # Also display
    plt.show()

    return plt.gcf()

def generate_summary_stats(data_dict):
    """Generate and print summary statistics"""
    print("\n" + "="*60)
    print("CLINVAR VARIANT COUNTS BY YEAR AND CLINICAL SIGNIFICANCE")
    print("="*60)

    categories = ['Pathogenic', 'Likely pathogenic', 'Uncertain significance', 'Likely benign', 'Benign']

    # Header
    print(f"{'Year':<6}", end="")
    for cat in categories:
        print(f"{cat:<20}", end="")
    print(f"{'Total':<15}")
    print("-" * 115)

    # Data rows
    for year in sorted(data_dict.keys()):
        year_data = data_dict[year]
        print(f"{year:<6}", end="")

        year_total = 0
        for cat in categories:
            count = year_data.get(cat, 0)
            year_total += count
            print(f"{count:<20,}", end="")

        print(f"{year_total:<15,}")

    # Growth analysis
    if len(data_dict) > 1:
        first_year = min(data_dict.keys())
        last_year = max(data_dict.keys())

        first_total = sum(data_dict[first_year].values())
        last_total = sum(data_dict[last_year].values())

        growth_factor = last_total / first_total if first_total > 0 else 0
        growth_percent = ((last_total - first_total) / first_total * 100) if first_total > 0 else 0

        print(f"\nGROWTH ANALYSIS ({first_year}-{last_year}):")
        print(f"  {first_year}: {first_total:,} variants")
        print(f"  {last_year}: {last_total:,} variants")
        print(f"  Growth: {growth_factor:.1f}x ({growth_percent:.1f}%)")

def main():
    """Main processing function"""
    print("ClinVar Stacked Area Chart Generator")
    print("="*50)

    # Categories to track
    categories = ['Pathogenic', 'Likely pathogenic', 'Uncertain significance', 'Likely benign', 'Benign']

    # Dictionary to store data for all years
    all_data = {}

    # Process each year
    for year in YEARS:
        df = load_and_filter_data(year)
        counts = count_clinical_significance(df, categories)
        all_data[year] = counts

        if df is not None:
            total = sum(counts.values())
            print(f"  {year} total variants: {total:,}")

    print(f"\nSuccessfully processed data for {len([y for y in YEARS if all_data[y] and any(all_data[y].values())])} years")

    # Generate summary statistics
    generate_summary_stats(all_data)

    # Create the chart
    print(f"\nGenerating stacked area chart...")
    output_file = "clinvar_clinical_significance_oct2024.png"
    create_stacked_area_chart(all_data, output_file)

    print(f"\n✅ Process completed successfully!")
    print(f"📊 Chart saved as: {output_file}")

if __name__ == "__main__":
    main()