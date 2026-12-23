# 3.2 Aggregates and grouping

**Stage 3 · SQL** · 7.9 h · block 3.2 of 7 · [in the roadmap](../../../ROADMAP.md)

## What to build

Five GROUP BY queries with HAVING: monthly counts, an average per category, the top 3 groups.

## The dataset

**Brazilian E-Commerce by Olist** · 9 CSVs, 9 MB zipped, 126 MB unzipped · CC BY-NC-SA 4.0

Download: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

Nine related tables with keys that actually join, so the ten SQL questions can be real questions: revenue by state, delivery late by seller, repeat customers.

## Acceptance criteria

- You can say why WHERE cannot filter a SUM() and HAVING can.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** Kaggle Intro to SQL, the first two lessons: getting started with SQL and BigQuery, then SELECT, FROM and WHERE.
- **DataCamp:** Intermediate SQL, ch. 3 Aggregate Functions and ch. 4 Sorting and Grouping

## The code

`3.2-aggregates-grouping.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 3.2 in that day's entry in `daily/`. The dashboard counts ticks, not files.
