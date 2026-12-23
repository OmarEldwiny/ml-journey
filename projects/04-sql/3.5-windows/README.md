# 3.5 Windows

**Stage 3 · SQL** · 7.8 h · block 3.5 of 7 · [in the roadmap](../../../ROADMAP.md)

## What to build

On one table: a running total, a rank per group, and a 7 day moving average.

## The dataset

**Brazilian E-Commerce by Olist** · 9 CSVs, 9 MB zipped, 126 MB unzipped · CC BY-NC-SA 4.0

Download: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

Nine related tables with keys that actually join, so the ten SQL questions can be real questions: revenue by state, delivery late by seller, repeat customers.

## Acceptance criteria

- You can explain ROW_NUMBER, RANK and DENSE_RANK on a tie you built yourself.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** Kaggle Advanced SQL, the analytic functions lessons.
- **DataCamp:** Nothing new: Kaggle Advanced SQL is the material for this block

## The code

`3.5-windows.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 3.5 in that day's entry in `daily/`. The dashboard counts ticks, not files.
