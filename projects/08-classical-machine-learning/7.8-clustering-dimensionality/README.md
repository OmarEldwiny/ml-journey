# 7.8 Clustering and dimensionality

**Stage 7 · Classical machine learning** · 12.8 h · block 7.8 of 9 · [in the roadmap](../../../ROADMAP.md)

## What to build

k-means on a real table: pick k with the elbow and the silhouette, then colour the points by cluster and by the truth.

## The dataset

**Telco Customer Churn** · one CSV, 7,043 rows · data files (c) original authors

Download: https://www.kaggle.com/datasets/blastchar/telco-customer-churn

A clean, small, mixed-type classification problem with an unbalanced target, so the baseline, the split and the metric choice all matter and are all visible.

## Acceptance criteria

- You can say what the clusters mean in business words, or say plainly that they mean nothing.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** HOML3 ch. 8 Dimensionality Reduction and ch. 9 Unsupervised Learning, notebooks 08 and 09.
- **DataCamp:** Unsupervised Learning in Python, all four chapters; Cluster Analysis in Python, ch. 1 to ch. 3

## The code

`7.8-clustering-dimensionality.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 7.8 in that day's entry in `daily/`. The dashboard counts ticks, not files.
