# 7.5 Trees and ensembles

**Stage 7 · Classical machine learning** · 12.8 h · block 7.5 of 9 · [in the roadmap](../../../ROADMAP.md)

## What to build

Fit a depth 3 tree, draw it, then a random forest and a boosted model on the same split. Table the three scores.

## The dataset

**Telco Customer Churn** · one CSV, 7,043 rows · data files (c) original authors

Download: https://www.kaggle.com/datasets/blastchar/telco-customer-churn

A clean, small, mixed-type classification problem with an unbalanced target, so the baseline, the split and the metric choice all matter and are all visible.

## Acceptance criteria

- You can point at the tree's first split and say why the model chose that feature.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** DSFS ch. 17 Decision Trees; HOML3 ch. 6 Decision Trees and ch. 7 Ensemble Learning, notebooks 06 and 07.
- **DataCamp:** Machine Learning with Tree-Based Models in Python, ch. 1, ch. 2 and ch. 3

## The code

`7.5-trees-ensembles.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 7.5 in that day's entry in `daily/`. The dashboard counts ticks, not files.
