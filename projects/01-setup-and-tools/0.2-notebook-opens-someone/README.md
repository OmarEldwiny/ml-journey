# 0.2 A notebook that opens someone else's data

**Stage 0 · Setup and tools** · 3.3 h · block 0.2 of 3 · [in the roadmap](../../../ROADMAP.md)

## What to build

New Colab notebook, load a Kaggle CSV straight from its URL, draw 3 charts with matplotlib.

## The dataset

**Palmer Archipelago penguins** · 3 small CSVs · CC0

Download: https://www.kaggle.com/datasets/parulpandey/palmer-archipelago-antarctica-penguin-data

Three files, a few hundred rows, no cleaning needed. The point of section 0 is that the notebook runs, not that the data is interesting.

## Acceptance criteria

- Close the tab, reopen tomorrow, Runtime then Run all: all 3 charts come back with no error.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** Colab's own Welcome to Colab notebook, cells 1 to 10.
- **DataCamp:** Nothing yet. DataCamp starts in 0.3.

## The code

`0.2-notebook-opens-someone.py` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 0.2 in that day's entry in `daily/`. The dashboard counts ticks, not files.
