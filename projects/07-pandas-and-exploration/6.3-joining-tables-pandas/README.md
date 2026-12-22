# 6.3 Joining tables in pandas

**Stage 6 · pandas and exploratory analysis** · 6.4 h · block 6.3 of 6 · [in the roadmap](../../../ROADMAP.md)

## What to build

Merge three tables into one summary: one inner join, one left join with a fill, one concat.

## The dataset

**New York City Airbnb Open Data** · 7.08 MB, 48,895 rows · CC0

Download: https://www.kaggle.com/datasets/dgomonov/new-york-city-airbnb-open-data

Prices, boroughs, room types, dates and coordinates: enough columns for five questions that need grouping, filtering and a chart each, without a merge.

## Acceptance criteria

- You predict the row count before every merge, and you are right.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** Python for Data Analysis ch. 8 Data Wrangling: Join, Combine and Reshape, for the merge semantics.
- **DataCamp:** Joining Data with pandas, all four chapters — already done before day 1 (Joining Data with Pandas)

## The code

`6.3-joining-tables-pandas.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 6.3 in that day's entry in `daily/`. The dashboard counts ticks, not files.
