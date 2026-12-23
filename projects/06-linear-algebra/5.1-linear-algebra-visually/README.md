# 5.1 Linear algebra, visually first

**Stage 5 · Linear algebra** · 11.5 h · block 5.1 of 2 · [in the roadmap](../../../ROADMAP.md)

## What to build

Write dot, matmul, transpose and a 2x2 inverse in pure Python, then check all four against numpy on random matrices.

## The dataset

**Red Wine Quality** · one CSV, 1,599 rows, 11 numeric columns · Open Database

Download: https://www.kaggle.com/datasets/uciml/red-wine-quality-cortez-et-al-2009

Eleven numeric features on the same scale-free footing is exactly what a PCA needs, and the covariance matrix is small enough to check by hand.

## Acceptance criteria

- Your matmul matches numpy on a 3x4 times 4x2, and you can draw what a projection does.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** 3Blue1Brown, the Essence of Linear Algebra series, all 16 short videos.
- **DataCamp:** Nothing yet: this section is visual, and DataCamp starts at 3.3

## The code

`5.1-linear-algebra-visually.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 5.1 in that day's entry in `daily/`. The dashboard counts ticks, not files.
