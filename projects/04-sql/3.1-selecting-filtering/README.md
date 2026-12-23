# 3.1 Selecting and filtering

**Stage 3 · SQL** · 7.9 h · block 3.1 of 7 · [in the roadmap](../../../ROADMAP.md)

## What to build

Load any CSV into SQLite, then write 10 SELECT and WHERE queries that answer questions you actually have about it.

## The dataset

**Brazilian E-Commerce by Olist** · 9 CSVs, 9 MB zipped, 126 MB unzipped · CC BY-NC-SA 4.0

Download: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

Nine related tables with keys that actually join, so the ten SQL questions can be real questions: revenue by state, delivery late by seller, repeat customers.

## Acceptance criteria

- You can write a WHERE with three conditions and predict the row count before running it.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** SQLBolt, every lesson up to and including the joins, in the browser.
- **DataCamp:** Introduction to SQL, both chapters (Relational Databases, Querying)

## The code

`3.1-selecting-filtering.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 3.1 in that day's entry in `daily/`. The dashboard counts ticks, not files.
