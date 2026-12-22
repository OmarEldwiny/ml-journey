# 8.2 Metrics you can compute by hand

**Stage 8 · Evaluation and experiments** · 6 h · block 8.2 of 5 · [in the roadmap](../../../ROADMAP.md)

## What to build

From a confusion matrix, compute precision, recall, F1 and the ROC points for three thresholds by hand, then check with sklearn.

## The dataset

**Credit Card Fraud Detection** · 150.83 MB, 284,807 rows, 0.172% fraud · Open Database

Download: https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud

The canonical example of a metric that lies: accuracy of 99.8% means nothing here. It is where calibration, thresholds and subgroup scores stop being theory.

## Acceptance criteria

- Your numbers match sklearn's, and you can say which threshold you would ship and why.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** PSDS ch. 5 Classification; DSfB ch. 8 Visualizing Model Performance.
- **DataCamp:** Supervised Learning with scikit-learn, ch. 3 Fine-Tuning Your Model

## The code

`8.2-metrics-you-can.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 8.2 in that day's entry in `daily/`. The dashboard counts ticks, not files.
