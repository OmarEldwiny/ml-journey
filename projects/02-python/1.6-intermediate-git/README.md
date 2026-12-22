# 1.6 Intermediate Git

**Stage 1 · Python and the tools around it** · 2.7 h · block 1.6 of 6 · [in the roadmap](../../../ROADMAP.md)

## What to build

Push the package to GitHub, work on a branch, open a pull request against your own main, merge it, then revert a commit you regret.

## The dataset

**Netflix Movies and TV Shows** · one CSV, about 8,800 rows · CC0

Download: https://www.kaggle.com/datasets/shivamb/netflix-shows

Dates written as text, durations like '90 min', country and cast as comma lists, missing directors. Every function in the module has something real to parse and a case to test.

## Acceptance criteria

- You can undo a pushed commit and say what happened to the history.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** Pro Git chapter 3, the remote and branching parts.
- **DataCamp:** Intermediate Git, every chapter and every exercise (2 hours).

## The code

`1.6-intermediate-git.py` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 1.6 in that day's entry in `daily/`. The dashboard counts ticks, not files.
