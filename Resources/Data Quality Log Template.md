<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../assets/coral-petal-ai-academy-dark.svg">
    <img alt="Coral Petal AI Academy" src="../assets/coral-petal-ai-academy-light.svg" width="320">
  </picture>
</p>

# Data-Quality Log

> **How to use this template (Lesson 3.3.7).** Copy this file before you start cleaning. For Project 1, save it as
> `projects/p1/p1_data_quality_log.md`. Every cleaning decision goes into the log: what the issue was, where, how
> many rows, what you decided, and why. Count the rows **before** you fix anything: once the data is clean, the
> evidence is gone. Delete these instruction lines when you're done.

**Project:** _for example, Project 1: The State of Nexa Mart_ · **Author:** _your name_ · **Last updated:** _YYYY-MM-DD_

## The log

One row per issue. Start with the issues in your data memo (`notes/data_memo.md`), and add every new one you find.

| # | Issue | Table.column | Rows affected | Decision | Reason |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |
| 4 | | | | | |
| 5 | | | | | |

- **Issue:** what's wrong, in plain words.
- **Table.column:** where it is, for example `orders.order_ts`. Use the table name alone when whole rows are
  affected.
- **Rows affected:** the count from the raw data, before cleaning.
- **Decision:** fix, remove, keep or flag.
- **Reason:** why that decision is right for this analysis.

## Expected empty values

Some cells are empty by design (Lesson 1.6.3 and the [data dictionary](../Resources/Data%20Dictionary.md)). List
the ones your analysis touches, so nobody "fixes" them by mistake.

| # | Table.column | Why it's empty |
|---|---|---|
| 1 | | |
| 2 | | |

## Did cleaning change the answers?

Compare at least one key number before and after cleaning.

| # | Number | Before cleaning | After cleaning | Did the conclusion change? |
|---|---|---|---|---|
| 1 | | | | |

## Before you hand it in

- [ ] Every issue in your data memo is in the log, with a decision and a reason
- [ ] Every count comes from the raw data, counted before cleaning
- [ ] Your cleaning code does exactly what the log says, and its row counts match the log
- [ ] Nothing in `Datasets/` was edited: the raw data stays as generated

---

<sub>Coral Petal AI™ Academy · Statistics for Data Science: Nexa Mart · Data-Quality Log Template</sub>
