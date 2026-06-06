# Data and Code for China's Future Industries in Production Network

This repository contains the data and code supporting the manuscript:

**China's Future Industries in Production Network: Structural Roles and Regional Linkages**

## Repository Structure

- `data/raw/`: raw input-output table used as the starting point for coefficient construction and local production-network analysis.
- `data/mapping/`: future-industry mapping labels.
- `data/metadata/`: sector and region metadata.
- `code/`: Python scripts for preprocessing, local network reconstruction, structural statistics, collaboration rankings, robustness checks, and figure generation.
- `outputs/`: reserved folder for regenerated empirical outputs.
- `Data_and_Code_Documentation.pdf`: documentation of data files, variable definitions, transformations, and execution order.
- `DATA_AVAILABILITY_STATEMENT.txt`: data availability statement used in the manuscript and submission system.
- `requirements.txt`: Python dependencies.

## Reproduction

Install dependencies:

```bash
pip install -r requirements.txt
```

Recommended execution order:

```bash
python code/pseudo_code_decompose+assemble.py
python code/pseudo_code_run.py
python code/ranking.py
python code/ranking_new.py
python code/illustrate.py
python code/drawout.py
```

Direct input coefficients, complete consumption coefficients, inverse matrices, local-network layers, and reported statistics are generated from the raw input-output table and the included scripts.

