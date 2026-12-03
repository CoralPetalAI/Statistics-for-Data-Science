"""Write the generated tables as CSV files with DuckDB (same bytes on every platform)."""
import duckdb

TABLE_ORDER = ["regions", "cities", "stores", "staff", "products", "customers", "loyalty_memberships",
               "orders", "order_items", "deliveries", "complaints", "returns", "fraud_checks",
               "store_daily_footfall", "campaigns", "campaign_regions", "survey_invitations",
               "survey_responses", "experiments", "experiment_sessions"]


def write_csv_files(tables, out_dir):
    out_dir.mkdir(parents=True, exist_ok=True)
    # Safety net: the data folder ignores itself, so it is never committed even if moved or renamed.
    (out_dir / ".gitignore").write_text("# Generated data: never commit to GitHub.\n*\n")
    for old in out_dir.glob("*.csv"):
        old.unlink()
    con = duckdb.connect()
    con.execute("SET preserve_insertion_order = true")
    for name in TABLE_ORDER:
        path = (out_dir / f"{name}.csv").as_posix().replace("'", "''")
        con.register("_df", tables[name])
        con.execute(f"COPY (SELECT * FROM _df) TO '{path}' (HEADER, DELIMITER ',')")
        con.unregister("_df")
    con.close()
