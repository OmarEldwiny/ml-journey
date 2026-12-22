# 7.4 Logistic regression

**Stage 7 · Classical machine learning** · 12.8 h · block 7.4 of 9 · [in the roadmap](../../../ROADMAP.md)

## What to build

Implement sigmoid plus gradient descent for a binary target, then compare coefficients and AUC with sklearn.

## The dataset

**Telco Customer Churn** · one CSV, 7,043 rows · data files (c) original authors

Download: https://www.kaggle.com/datasets/blastchar/telco-customer-churn

A clean, small, mixed-type classification problem with an unbalanced target, so the baseline, the split and the metric choice all matter and are all visible.

## Acceptance criteria

- Your loss falls at every step and your AUC is within 0.02 of sklearn's.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** DSFS ch. 16 Logistic Regression.
- **DataCamp:** Introduction to Regression with statsmodels in Python, ch. 4 Simple Logistic Regression Modeling

## The code

`7.4-logistic-regression.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 7.4 in that day's entry in `daily/`. The dashboard counts ticks, not files.
