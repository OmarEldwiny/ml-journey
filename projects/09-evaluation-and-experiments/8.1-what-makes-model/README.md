# 8.1 What makes a model good

**Stage 8 · Evaluation and experiments** · 7 h · block 8.1 of 5 · [in the roadmap](../../../ROADMAP.md)

## What to build

Take your stage 5 model and write the 10 rules of ML that apply to it, one sentence each on how you meet or break it.

## The dataset

**Credit Card Fraud Detection** · 150.83 MB, 284,807 rows, 0.172% fraud · Open Database

Download: https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud

The canonical example of a metric that lies: accuracy of 99.8% means nothing here. It is where calibration, thresholds and subgroup scores stop being theory.

## Acceptance criteria

- Each of your ten lines names something in your own code.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** DSfB ch. 5 Overfitting and Its Avoidance and ch. 7 What Is a Good Model; Google's Rules of ML, once, end to end.
- **DataCamp:** Nothing new. This section is argument, not syntax

## The code

`8.1-what-makes-model.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 8.1 in that day's entry in `daily/`. The dashboard counts ticks, not files.
