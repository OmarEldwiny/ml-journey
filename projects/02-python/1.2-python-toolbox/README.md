# 1.2 Python Toolbox

**Stage 1 · Python and the tools around it** · 2.7 h · block 1.2 of 6 · [in the roadmap](../../../ROADMAP.md)

## What to build

Rewrite one loop in your cleaning code as a comprehension, and stream a large CSV with a generator instead of list().

## The dataset

**Netflix Movies and TV Shows** · one CSV, about 8,800 rows · CC0

Download: https://www.kaggle.com/datasets/shivamb/netflix-shows

Dates written as text, durations like '90 min', country and cast as comma lists, missing directors. Every function in the module has something real to parse and a case to test.

## Acceptance criteria

- The script handles a file bigger than your memory without dying.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** Nothing. Bring the messy file from section 0.
- **DataCamp:** Python Toolbox, every chapter and every exercise (4 hours).

## The code

`1.2-python-toolbox.py` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 1.2 in that day's entry in `daily/`. The dashboard counts ticks, not files.
