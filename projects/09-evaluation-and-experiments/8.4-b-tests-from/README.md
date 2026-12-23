# 8.4 A/B tests, from design to decision

**Stage 8 · Evaluation and experiments** · 7 h · block 8.4 of 5 · [in the roadmap](../../../ROADMAP.md)

## What to build

Analyse a public A/B dataset end to end: power first, then the test, then the decision with the cost of each error.

## The dataset

**Credit Card Fraud Detection** · 150.83 MB, 284,807 rows, 0.172% fraud · Open Database

Download: https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud

The canonical example of a metric that lies: accuracy of 99.8% means nothing here. It is where calibration, thresholds and subgroup scores stop being theory.

## Acceptance criteria

- Your write-up says what you would have done if the result had gone the other way.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** PSDS ch. 3, read again now for the design; Experiment Guide, the sections on power and peeking.
- **DataCamp:** Hypothesis Testing in Python, ch. 3 Proportion Tests

## The code

`8.4-b-tests-from.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 8.4 in that day's entry in `daily/`. The dashboard counts ticks, not files.
