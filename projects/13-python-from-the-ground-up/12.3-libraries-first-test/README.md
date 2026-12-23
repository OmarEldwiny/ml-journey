# 12.3 Libraries, and the first test

**Stage 12 · Python from the ground up** · 11.7 h · block 12.3 of 6 · [in the roadmap](../../../ROADMAP.md)

## What to build

Move the parsing into grades/io.py and write 3 pytest tests: empty file, missing column, a normal file.

## The dataset

**Data Science Job Salaries** · one CSV, 607 rows · CC0

Download: https://www.kaggle.com/datasets/ruchi798/data-science-job-salaries

Salaries in mixed currencies, experience levels as text, remote ratios: a good file for a command line tool that has to parse arguments and survive bad values.

## Acceptance criteria

- pytest -q passes, and it fails when you break the parser on purpose.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** CS50P week 4 Libraries and week 5 Unit Tests.
- **DataCamp:** Introduction to Python, ch. 3 Functions and Packages; Writing Functions in Python, ch. 1 Best Practices — already done before day 1 (Introduction to Python)

## The code

`12.3-libraries-first-test.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 12.3 in that day's entry in `daily/`. The dashboard counts ticks, not files.
