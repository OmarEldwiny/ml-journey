# 4.4 Hypothesis tests, by hand then by library

**Stage 4 · Statistics** · 10.9 h · block 4.4 of 6 · [in the roadmap](../../../ROADMAP.md)

## What to build

Two sample t-test on a real dataset: compute t and p with the formulas, then check with scipy, then write the conclusion in one sentence.

## The dataset

**Cookie Cats A/B test** · 2.8 MB, 90,189 players · not stated on the page (it is DataCamp's own project data)

Download: https://www.kaggle.com/datasets/yufengsui/mobile-games-ab-testing

A real randomised test with a gate placement, retention and game rounds. Small enough to compute every number by hand before touching a library.

## Acceptance criteria

- Your hand p-value matches scipy to 3 decimals, and your sentence says what the p-value is not.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** PSDS ch. 3 Statistical Experiments and Significance Testing; DSFS ch. 7 Hypothesis and Inference.
- **DataCamp:** Hypothesis Testing in Python, ch. 1 Hypothesis Testing Fundamentals and ch. 2 Two-Sample and ANOVA Tests

## The code

`4.4-hypothesis-tests-by.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 4.4 in that day's entry in `daily/`. The dashboard counts ticks, not files.
