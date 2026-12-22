# 4.5 Gradient descent, the engine of everything after

**Stage 4 · Statistics** · 10.9 h · block 4.5 of 6 · [in the roadmap](../../../ROADMAP.md)

## What to build

Fit a line to noisy data by gradient descent from scratch, plot the loss per epoch, compare the coefficients with statsmodels.

## The dataset

**Cookie Cats A/B test** · 2.8 MB, 90,189 players · not stated on the page (it is DataCamp's own project data)

Download: https://www.kaggle.com/datasets/yufengsui/mobile-games-ab-testing

A real randomised test with a gate placement, retention and game rounds. Small enough to compute every number by hand before touching a library.

## Acceptance criteria

- Coefficients within 1% of statsmodels, and the loss curve falls and then flattens.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** DSFS ch. 8 Gradient Descent.
- **DataCamp:** Introduction to Regression with statsmodels in Python, ch. 1 Simple Linear Regression Modeling

## The code

`4.5-gradient-descent-engine.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 4.5 in that day's entry in `daily/`. The dashboard counts ticks, not files.
