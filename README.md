<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/coral-petal-ai-academy-dark.svg">
    <img alt="Coral Petal AI Academy" src="assets/coral-petal-ai-academy-light.svg" width="420">
  </picture>
</p>

# Statistics for Data Science: Nexa Mart

A **Petal Pro** program from the Coral Petal AI Academy. You join Coral Petal AI as a data scientist on the
**Nexa Mart** engagement and answer its leadership team's business questions with statistics.

[![Validate data](https://github.com/CoralPetalAI/Statistics-for-Data-Science/actions/workflows/validate-data.yml/badge.svg)](https://github.com/CoralPetalAI/Statistics-for-Data-Science/actions/workflows/validate-data.yml)

This repository is your workspace for the whole program. It generates the Nexa Mart dataset on your own
computer, and **every student generates exactly the same data**, so your results match the lessons, your
classmates' work and the solution walkthroughs.

## Quick start

New to Python, Git or VS Code? The [Setup Guide](Resources/Setup%20Guide.md) ([PDF](Resources/Setup%20Guide.pdf))
walks you through every step below on Windows and Mac, with fixes for the common errors.

### 1. Fork and clone this repository

Fork [CoralPetalAI/Statistics-for-Data-Science](https://github.com/CoralPetalAI/Statistics-for-Data-Science)
on GitHub (your fork becomes your portfolio), then clone your fork:

```bash
git clone https://github.com/<your-username>/Statistics-for-Data-Science.git
cd Statistics-for-Data-Science
```

### 2. Create a virtual environment and install the packages

Use **Python 3.12**, as in Lesson 1.3. Python 3.13 also works.

**Windows**
```bash
py -3.12 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

**Mac / Linux**
```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Install `requirements.txt` exactly as given: the package versions are fixed so that everyone's data is identical.

### 3. Generate the data

```bash
python generate_data.py
```

This takes about a minute and about 1 GB of memory, and creates the folder **`Datasets`** with 20 CSV files
(about 250 MB).

### 4. Check your data

```bash
python validate_data.py
```

You should see `All files match. Your data is identical to everyone else's.`
If not, re-run `pip install -r requirements.txt`, then generate the data again.

## The data

| Domain | CSV files |
|---|---|
| Geography & stores | `regions`, `cities`, `stores`, `staff`, `store_daily_footfall` |
| Products | `products` |
| Customers | `customers`, `loyalty_memberships` |
| Sales | `orders`, `order_items`, `returns` |
| Service | `deliveries`, `complaints` |
| Risk | `fraud_checks` |
| Marketing | `campaigns`, `campaign_regions`, `survey_invitations`, `survey_responses` |
| Digital | `experiments`, `experiment_sessions` |

- Covers **1 January 2023 to 31 December 2025**; all money is in **US dollars**.
- About 50,000 customers, 1 million orders and 2.5 million order lines.
- The data is **deliberately messy** (duplicates, missing values, odd values), just like real company data.

### Reading the data

All code in this program reads the CSV files from the **`Datasets`** folder in the repository root.
Lesson notebooks live in `notebooks/` (data at `../Datasets/`); project notebooks live in
`projects/p1/` to `projects/p5/` (data at `../../Datasets/`).

**pandas** (from a notebook in `notebooks/`)
```python
import pandas as pd
orders = pd.read_csv("../Datasets/orders.csv", parse_dates=["order_ts"])
```

**SQL with DuckDB**: query the CSV files directly
```python
import duckdb
duckdb.sql("""
    SELECT channel, COUNT(*) AS orders, ROUND(AVG(net_amount), 2) AS avg_order_value
    FROM '../Datasets/orders.csv'
    GROUP BY channel
""").show()
```

Or load every file in `Datasets` as a table in one step (recommended). `connect()` always finds `Datasets/`
in the repository root:
```python
import sys; sys.path.insert(0, "../Nexa-Mart-Data-Scripts")   # in projects/pN/: "../../Nexa-Mart-Data-Scripts"
from nexa.db import connect
con = connect()                                   # one view per CSV file in Datasets/
con.sql("SELECT COUNT(*) FROM orders").show()
```

## Never commit the data to GitHub

The data is large and everyone can recreate it, so it **must not** be pushed to GitHub. This is already handled:

- `.gitignore` excludes the `Datasets/` folder and data files (`*.csv`, `*.parquet`, `*.duckdb`, `*.xlsx`, ...)
  anywhere in the repository.
- `generate_data.py` also puts its own `.gitignore` inside the data folder, so the data stays ignored even if
  you generate it somewhere else in the repository.

Before every commit, run `git status` and check that no data files are listed. Don't remove these rules from
`.gitignore`, and never use `git add -f` on data files.

## Options

| Option | Default | Purpose |
|---|---|---|
| `--seed` | `2026` | Random seed. **Always use the default for course work.** |
| `--scale` | `1.0` | Dataset size (1.0 = 50,000 customers). Use `0.2` for a quick test. |
| `--out-dir` | `Datasets` | Output folder |

## How reproducibility works

1. One seed (`2026`) drives every random number, split into independent random streams (customers, orders,
   returns, ...) with `numpy.random.SeedSequence`, so the same seed always gives the same data.
2. Nothing depends on the clock or on unseeded randomness.
3. `requirements.txt` pins exact package versions, because new NumPy or pandas releases can change random output.
4. `generate_data.py` records the row count and SHA-256 checksum of every CSV in `Datasets/manifest.json`;
   `validate_data.py` compares them with `Nexa-Mart-Data-Scripts/reference_manifest.json`.
5. Every change to this repository is checked on Windows, macOS and Linux (the badge above).

## Why the data engine is sealed

The engine that builds Nexa Mart's data (`Nexa-Mart-Data-Scripts/nexa/_engine/`) ships compiled, on purpose.
Like any company's data, Nexa Mart's holds patterns and surprises that you'll uncover lesson by lesson, and
reading them in the code would spoil the investigation. Everything you need to work with the data is open:
`generate_data.py`, `validate_data.py` and the `nexa.db` helper.

## Repository layout

```
README.md                     this file
Statistics for Data Science - Course Structure.pdf
                              every course, module and lesson, with the quizzes, projects and final exam
requirements.txt              pinned Python packages
generate_data.py              step 3: generate the data
validate_data.py              step 4: check the data
.gitignore                    keeps the data out of GitHub
Nexa-Mart-Data-Scripts/
    nexa/                     helpers: db.connect() for SQL, data checks
    nexa/_engine/             the sealed data engine (one build per Python version)
    reference_manifest.json   expected checksums for seed 2026, scale 1.0
Datasets/                     created by generate_data.py; all code reads from here (ignored by Git)
Resources/                    Engagement Brief, Setup Guide, Data Dictionary, cheat sheets and templates
```

You'll add these as you work through the lessons:

```
notebooks/                    your lesson notebooks (data at ../Datasets/)
projects/p1/ ... p5/          your project work (data at ../../Datasets/)
notes/                        your notes and data memo
src/                          your reusable code (cleaning.py, Module 3)
```

## Getting help

Book a 1:1 session with a Coral Petal AI instructor, ask the Petal Agents on your student dashboard, or post in
the Slack community. Learn more at [coralpetal.ai](https://coralpetal.ai).

---

© 2026 Coral Petal AI. All rights reserved.
