# 7.9 The DataCamp machine learning courses

**Stage 7 · Classical machine learning** · 12.8 h · block 7.9 of 9 · [in the roadmap](../../../ROADMAP.md)

## What to build

Run the same split through three of your own models and the four from the courses, and table the scores against the baseline.

## The dataset

**Telco Customer Churn** · one CSV, 7,043 rows · data files (c) original authors

Download: https://www.kaggle.com/datasets/blastchar/telco-customer-churn

A clean, small, mixed-type classification problem with an unbalanced target, so the baseline, the split and the metric choice all matter and are all visible.

## Acceptance criteria

- The best score is explained by the model, not by a lucky split.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** scikit-learn user guide, the model selection and ensemble sections.
- **DataCamp:** Supervised Learning with scikit-learn (4 h), Unsupervised Learning in Python (4 h), Machine Learning with Tree-Based Models (5 h), Machine Learning for Business (2 h).

## The code

`7.9-datacamp-machine-learning.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 7.9 in that day's entry in `daily/`. The dashboard counts ticks, not files.
