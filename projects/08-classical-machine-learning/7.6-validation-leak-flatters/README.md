# 7.6 Validation, and the leak that flatters you

**Stage 7 · Classical machine learning** · 12.8 h · block 7.6 of 9 · [in the roadmap](../../../ROADMAP.md)

## What to build

Build a pipeline with a deliberate leak, scale or impute before the split, show the inflated score, fix it, show the honest one.

## The dataset

**Telco Customer Churn** · one CSV, 7,043 rows · data files (c) original authors

Download: https://www.kaggle.com/datasets/blastchar/telco-customer-churn

A clean, small, mixed-type classification problem with an unbalanced target, so the baseline, the split and the metric choice all matter and are all visible.

## Acceptance criteria

- Both numbers are in the notebook, labelled, and you can say which one an interviewer would catch.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** HOML3 ch. 2 End-to-End Project, notebook 02, and the cross-validation part of ch. 4; Kaggle Intermediate Machine Learning.
- **DataCamp:** Model Validation in Python, ch. 1, ch. 2 and ch. 3

## The code

`7.6-validation-leak-flatters.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 7.6 in that day's entry in `daily/`. The dashboard counts ticks, not files.
