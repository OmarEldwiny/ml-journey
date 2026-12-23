# 3.4 Subqueries and CTEs

**Stage 3 · SQL** · 7.9 h · block 3.4 of 7 · [in the roadmap](../../../ROADMAP.md)

## What to build

Rewrite the three ugliest queries from 2.3 as CTEs, each CTE doing exactly one thing.

## The dataset

**Brazilian E-Commerce by Olist** · 9 CSVs, 9 MB zipped, 126 MB unzipped · CC BY-NC-SA 4.0

Download: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

Nine related tables with keys that actually join, so the ten SQL questions can be real questions: revenue by state, delivery late by seller, repeat customers.

## Acceptance criteria

- Each query now reads top to bottom like a sentence.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** pgexercises, the second half of Joins and Subqueries.
- **DataCamp:** Joining Data in SQL, ch. 4 Subqueries

## The code

`3.4-subqueries-ctes.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 3.4 in that day's entry in `daily/`. The dashboard counts ticks, not files.
