# 8.3 Calibration and subgroups

**Stage 8 · Evaluation and experiments** · 7 h · block 8.3 of 5 · [in the roadmap](../../../ROADMAP.md)

## What to build

A reliability curve, plus a table of recall per subgroup (city, age band), plus one sentence on which group the model fails.

## The dataset

**Credit Card Fraud Detection** · 150.83 MB, 284,807 rows, 0.172% fraud · Open Database

Download: https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud

The canonical example of a metric that lies: accuracy of 99.8% means nothing here. It is where calibration, thresholds and subgroup scores stop being theory.

## Acceptance criteria

- You found a subgroup where the model is materially worse, or you can show it is not.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** HOML3 ch. 3, the precision and recall tradeoff section; the permutation importance chapter of Interpretable Machine Learning.
- **DataCamp:** Model Validation in Python, ch. 2 Validation Basics

## The code

`8.3-calibration-subgroups.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 8.3 in that day's entry in `daily/`. The dashboard counts ticks, not files.
