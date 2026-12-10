<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../assets/coral-petal-ai-academy-dark.svg">
    <img alt="Coral Petal AI Academy" src="../assets/coral-petal-ai-academy-light.svg" width="320">
  </picture>
</p>

# Cheat Sheet: Getting Started

**Statistics for Data Science: Nexa Mart** · Module 1

The commands and ideas of Module 1 in one place: your workspace, Git, the Nexa Mart data, SQL, pandas, charts and
the data model. The [Setup Guide](Setup%20Guide.md) has every setup step in full, and the
[Data Dictionary](Data%20Dictionary.md) explains every table and column.

## 1. Your workspace

Run these in the VS Code terminal, inside your project folder. Where the two systems differ, follow yours.

**Windows**

```powershell
python -m venv .venv                # once: create the environment
.venv\Scripts\activate              # every new terminal
pip install -r requirements.txt     # once, with (.venv) showing
```

**Mac**

```bash
python3 -m venv .venv               # once: create the environment
source .venv/bin/activate           # every new terminal
pip install -r requirements.txt     # once, with (.venv) showing
```

Your terminal line starts with `(.venv)` when the environment is active. In a notebook, click **Select Kernel** and
choose **.venv**.

## 2. Git and GitHub

| # | Command | What it does |
|---|---|---|
| 1 | `git clone <link>` | Copies a repository (your fork) to your computer |
| 2 | `git status` | Shows what has changed |
| 3 | `git add <file>` | Chooses the changes to save |
| 4 | `git commit -m "message"` | Saves them, with a short message |
| 5 | `git push` | Uploads your commits to GitHub |
| 6 | `git pull` | Downloads the latest changes |

Once, before your first commit: `git config --global user.name "Your Name"` and
`git config --global user.email "you@example.com"`, with the email address you used for GitHub.

The three golden rules: never push data; never commit passwords, tokens or keys; write commit messages that say what
you changed (`Add sales by region chart`, not `update`). And one habit: run `git status` before every commit.

## 3. The Nexa Mart data

```bash
python generate_data.py     # creates the Datasets folder: twenty tables as CSV files
python validate_data.py     # every table says OK: your data matches everyone else's
```

The fixed seed and the pinned package versions give every learner the same data. A table that doesn't match almost
always means a package version: activate `.venv`, run `pip install -r requirements.txt`, then generate again. The
`.gitignore` file keeps the data off GitHub.

## 4. SQL with DuckDB

Load every CSV in the Datasets folder as a table, then query it by name:

```python
import sys
sys.path.insert(0, "../Nexa-Mart-Data-Scripts")
from nexa.db import connect
con = connect()

con.sql("SELECT * FROM orders LIMIT 5").show()
```

| # | Clause | What it does |
|---|---|---|
| 1 | `SELECT … FROM …` | Chooses the columns, and the table; `*` means all columns |
| 2 | `WHERE` | Filters rows; combine conditions with `AND`, `OR` |
| 3 | `GROUP BY` | Calculates the summaries for each group |
| 4 | `HAVING` | Filters groups, after they're summarized |
| 5 | `ORDER BY … DESC` | Sorts, largest first with `DESC` |
| 6 | `LIMIT` | Keeps the result short while you explore |

Write the clauses in that order. Aggregations summarize many rows into one number: `COUNT(*)`, `SUM`, `AVG`,
`MIN`, `MAX`; `AS` gives each result a name. A join connects two tables on a shared column:
`FROM order_items oi JOIN products p ON oi.product_id = p.product_id` keeps only the rows that match in both
(`oi` and `p` are aliases). A `LEFT JOIN` keeps every row of the first table, so it finds what's missing, such as
customers with no orders (`WHERE o.order_id IS NULL`).

## 5. pandas and charts

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

orders = pd.read_csv("../Datasets/orders.csv", parse_dates=["order_ts"])
customers = pd.read_csv("../Datasets/customers.csv")
orders.head()                                          # the first rows
orders.shape                                           # (rows, columns)
orders.info()                                          # each column and its type
orders.describe()                                      # quick statistics

app_orders = orders[orders["channel"] == "App"]        # like WHERE
orders.groupby("payment_method")["net_amount"].mean()  # like GROUP BY
counts = orders.groupby("payment_method").size()       # rows per group
counts.sort_values(ascending=False).head(3)            # biggest three first
orders_customers = orders.merge(customers, on="customer_id")  # like a join
con.sql("SELECT ...").df()                             # a SQL result as a DataFrame
```

| # | Chart | Shows | Code |
|---|---|---|---|
| 1 | Line | Change over time | `.dt.to_period("M")` for the month, then `.plot()` |
| 2 | Bar | Groups compared | `sns.barplot` |
| 3 | Histogram | How values are spread out | `sns.histplot` |
| 4 | Scatter | How two numbers relate | `sns.scatterplot` |

Give every chart a title and axis labels: `plt.title`, `plt.xlabel`, `plt.ylabel`.

## 6. The data model and data quality

- **Primary key:** a column that identifies each row, such as `customer_id` in `customers`.
- **Foreign key:** a column that points to a row in another table, such as `customer_id` in `orders`.
- **One-to-many:** one customer places many orders. **Many-to-many:** a table in the middle connects them, as
  `order_items` connects orders and products.
- **Grain:** what one row represents. Know it before you count or add anything.
- **Three first checks:** missing values with `.isna().sum()`, duplicate rows with `.duplicated().sum()`, odd values
  with `.describe()`. Find the problems and write them down; cleaning comes in Module 3.
- **Personal data:** never commit the data, never share customer rows (not even in a screenshot), and report groups,
  not people.
- **Data memo:** copy the [Data Memo Template](Data%20Memo%20Template.md) into your `notes` folder, fill in its seven
  sections, then commit and push it.

---

<sub>Coral Petal AI™ Academy · Statistics for Data Science: Nexa Mart · Cheat Sheet: Getting Started</sub>
