# 8.2 Tests that catch the next bug

**Stage 8 · Shipping and engineering** · 8.5 h · block 8.2 of 5 · [in the roadmap](../../../ROADMAP.md)

## What to build

Five pytest tests: happy path, bad input, missing field, a known answer case, and the output shape. Then run them in GitHub Actions.

## Acceptance criteria

- pytest finishes in under 5 seconds and CI runs it on every push.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** Nothing to read: the DataCamp chapters are the material.
- **DataCamp:** Introduction to Testing in Python, all four chapters

## The code

`8.2-tests-catch-next.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 8.2 in that day's entry in `daily/`. The dashboard counts ticks, not files.
