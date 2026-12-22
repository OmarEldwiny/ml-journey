# 6.1 NumPy arrays instead of loops

**Stage 6 · pandas and exploratory analysis** · 6.4 h · block 6.1 of 6 · [in the roadmap](../../../ROADMAP.md)

## What to build

Ten drills: broadcasting, boolean masks, fancy indexing, np.where. Each answer is one line with no loop.

## The dataset

**New York City Airbnb Open Data** · 7.08 MB, 48,895 rows · CC0

Download: https://www.kaggle.com/datasets/dgomonov/new-york-city-airbnb-open-data

Prices, boroughs, room types, dates and coordinates: enough columns for five questions that need grouping, filtering and a chart each, without a merge.

## Acceptance criteria

- You rewrote a loop over a million rows as one vectorised line and timed the difference.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** Python for Data Analysis ch. 4 NumPy Basics is the spine. If a section reads too abstract, the Python Data Science Handbook ch. 2 notebooks are the same ideas as cells you can run.
- **DataCamp:** Introduction to Python, ch. 4 NumPy — already done before day 1 (Introduction to Python)

## The code

`6.1-numpy-arrays-instead.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 6.1 in that day's entry in `daily/`. The dashboard counts ticks, not files.
