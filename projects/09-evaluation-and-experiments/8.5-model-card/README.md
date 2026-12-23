# 8.5 The model card

**Stage 8 · Evaluation and experiments** · 7 h · block 8.5 of 5 · [in the roadmap](../../../ROADMAP.md)

## What to build

One page: intended use, training data, metrics overall and per subgroup, failure modes, who gets hurt.

## The dataset

**Credit Card Fraud Detection** · 150.83 MB, 284,807 rows, 0.172% fraud · Open Database

Download: https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud

The canonical example of a metric that lies: accuracy of 99.8% means nothing here. It is where calibration, thresholds and subgroup scores stop being theory.

## Acceptance criteria

- A colleague who did not build it reads the card and can name a case where it should not be used.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** DSfB ch. 7 again, for the language of a good model.
- **DataCamp:** Nothing new

## The code

`8.5-model-card.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 8.5 in that day's entry in `daily/`. The dashboard counts ticks, not files.
