# 4.2 Distributions and the central limit theorem

**Stage 4 · Statistics** · 12.9 h · block 4.2 of 6 · [in the roadmap](../../../ROADMAP.md)

## What to build

Draw 10,000 samples of size 30 from an exponential distribution and plot the distribution of their means.

## The dataset

**Cookie Cats A/B test** · 2.8 MB, 90,189 players · not stated on the page (it is DataCamp's own project data)

Download: https://www.kaggle.com/datasets/yufengsui/mobile-games-ab-testing

A real randomised test with a gate placement, retention and game rounds. Small enough to compute every number by hand before touching a library.

## Acceptance criteria

- The plot is normal even though the data is not, and you can say what that buys you for a confidence interval.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** PSDS ch. 2 Data and Sampling Distributions.
- **DataCamp:** Introduction to Statistics in Python, ch. 3 More Distributions and the Central Limit Theorem; Sampling in Python, ch. 3 Sampling Distributions — already done before day 1 (Introduction to Statistics in Python)

## The code

`4.2-distributions-central-limit.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 4.2 in that day's entry in `daily/`. The dashboard counts ticks, not files.
