# 6.4 Cleaning, with a log

**Stage 6 · pandas and exploratory analysis** · 7.5 h · block 6.4 of 6 · [in the roadmap](../../../ROADMAP.md)

## What to build

Clean a messy file of 2000 rows or more and write data_quality.md: one line per decision and the reason.

## The dataset

**New York City Airbnb Open Data** · 7.08 MB, 48,895 rows · CC0

Download: https://www.kaggle.com/datasets/dgomonov/new-york-city-airbnb-open-data

Prices, boroughs, room types, dates and coordinates: enough columns for five questions that need grouping, filtering and a chart each, without a merge.

## Acceptance criteria

- Someone else can rerun your cleaning script on next month's file and get a clean table.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** Nothing to read: this section is the work.
- **DataCamp:** Cleaning Data in Python, all four chapters; Exploratory Data Analysis in Python, ch. 2 Data Cleaning and Imputation — already done before day 1 (Exploratory Data Analysis in Python)

## The code

`6.4-cleaning-log.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 6.4 in that day's entry in `daily/`. The dashboard counts ticks, not files.
