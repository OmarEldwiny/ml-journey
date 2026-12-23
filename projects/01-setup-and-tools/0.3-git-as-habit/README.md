# 0.3 Git as a habit, not a ceremony

**Stage 0 · Setup and tools** · 3.3 h · block 0.3 of 3 · [in the roadmap](../../../ROADMAP.md)

## What to build

Push mean.py: 5 commits with real messages, one branch, one merge, and one git revert you can explain.

## The dataset

**Palmer Archipelago penguins** · 3 small CSVs · CC0

Download: https://www.kaggle.com/datasets/parulpandey/palmer-archipelago-antarctica-penguin-data

Three files, a few hundred rows, no cleaning needed. The point of section 0 is that the notebook runs, not that the data is interesting.

## Acceptance criteria

- git log --oneline reads like a list of decisions, and you can undo your last commit without looking it up.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** Pro Git ch. 2 Git Basics and ch. 3 Git Branching: the parts on committing, undoing and merging.
- **DataCamp:** Introduction to Git, both chapters (Introduction to Git, Version history)

## The code

`0.3-git-as-habit.py` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 0.3 in that day's entry in `daily/`. The dashboard counts ticks, not files.
