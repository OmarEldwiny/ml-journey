# 10.2 Tests that catch the next bug

**Stage 10 · Shipping and engineering** · 8.5 h · block 10.2 of 5 · [in the roadmap](../../../ROADMAP.md)

## What to build

Five pytest tests: happy path, bad input, missing field, a known answer case, and the output shape. Then run them in GitHub Actions.

## The dataset

**Telco Customer Churn, served** · the model from section 7 · data files (c) original authors

Download: https://www.kaggle.com/datasets/blastchar/telco-customer-churn

Shipping is not a new dataset, it is the model you already built behind a URL. Deploying a model you have not evaluated would teach the wrong lesson.

## Acceptance criteria

- pytest finishes in under 5 seconds and CI runs it on every push.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** Nothing to read: the DataCamp chapters are the material.
- **DataCamp:** Introduction to Testing in Python, all four chapters

## The code

`10.2-tests-catch-next.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 10.2 in that day's entry in `daily/`. The dashboard counts ticks, not files.
