# 1.4 Developing Python Packages

**Stage 1 · Python and the tools around it** · 2.7 h · block 1.4 of 6 · [in the roadmap](../../../ROADMAP.md)

## What to build

Turn clean/ into a package with an __init__.py and a README, importable from any folder with one pip install -e .

## The dataset

**Netflix Movies and TV Shows** · one CSV, about 8,800 rows · CC0

Download: https://www.kaggle.com/datasets/shivamb/netflix-shows

Dates written as text, durations like '90 min', country and cast as comma lists, missing directors. Every function in the module has something real to parse and a case to test.

## Acceptance criteria

- A fresh terminal can import it from anywhere without you touching sys.path.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** Nothing separate.
- **DataCamp:** Developing Python Packages, every chapter and every exercise (4 hours).

## The code

`1.4-developing-python-packages.py` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 1.4 in that day's entry in `daily/`. The dashboard counts ticks, not files.
