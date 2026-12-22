# 7.2 Nearest neighbours and naive Bayes, by hand

**Stage 7 · Classical machine learning** · 12.8 h · block 7.2 of 9 · [in the roadmap](../../../ROADMAP.md)

## What to build

Write kNN and naive Bayes in numpy, about 60 lines each, then compare accuracy with sklearn on the same split.

## The dataset

**Telco Customer Churn** · one CSV, 7,043 rows · data files (c) original authors

Download: https://www.kaggle.com/datasets/blastchar/telco-customer-churn

A clean, small, mixed-type classification problem with an unbalanced target, so the baseline, the split and the metric choice all matter and are all visible.

## Acceptance criteria

- Your accuracy is within a point of sklearn's, and you know why the gap is not zero.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** DSFS ch. 12 k-Nearest Neighbors and ch. 13 Naive Bayes; HOML3 ch. 3 Classification, notebook 03.
- **DataCamp:** Supervised Learning with scikit-learn, ch. 1 Classification

## The code

`7.2-nearest-neighbours-naive.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 7.2 in that day's entry in `daily/`. The dashboard counts ticks, not files.
