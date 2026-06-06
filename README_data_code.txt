Data and code package for peer review

This compact package contains the raw input-output table, metadata, future-industry
mapping labels, processing and analysis scripts, and documentation needed to verify
the empirical results reported in the manuscript "China's Future Industries in
Production Network: Structural Roles and Regional Linkages".

The package is anonymized for peer review. It does not contain author names or
author affiliations.

Package structure

1. data/raw
   - raw_input_output_table.xlsx
     Raw input-output table used as the starting point for coefficient construction
     and local production-network analysis.

2. data/mapping
   - future_industry_mapping_labels.xlsx
     Mapping between input-output industries and future-industry groups.

3. data/metadata
   - City_name.xlsx, Sector_name.xlsx, and selected metadata CSV files.
     Metadata for province/city and sector labels.

4. code
   Python scripts for preprocessing, local network reconstruction, structural
   statistics, collaboration rankings, robustness checks, and figure generation.

5. outputs
   Output directory for replicated results.

Recommended environment

Python 3.9 or later with numpy, pandas, scipy, matplotlib, networkx, and openpyxl.

Execution order

Step 1. Unzip the package and set the unzipped folder as the working directory.

Step 2. Inspect the raw input-output table and the future-industry mapping labels.
Direct input coefficients, complete consumption coefficients, Leontief-type inverse
matrices, final-demand shares, local-network layers, and all reported statistics are
derived by code and are not provided as separate data files.

Step 3. Run:
python code/pseudo_code_decompose+assemble.py

Step 4. Run centrality and robustness scripts if needed:
python code/pseudo_code_run.py

Step 5. Generate ranking tables:
python code/ranking.py
python code/ranking_new.py

Step 6. Generate figures:
python code/illustrate.py
python code/drawout.py

Notes

The package intentionally excludes intermediate matrices, precomputed complete
consumption coefficients, and final result tables because these objects are
generated from the raw input-output table and the included scripts. This design
keeps the supplementary package compact while preserving reproducibility.
