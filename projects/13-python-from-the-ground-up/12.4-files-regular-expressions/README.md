# 12.4 Files and regular expressions

**Stage 12 · Python from the ground up** · 11.7 h · block 12.4 of 6 · [in the roadmap](../../../ROADMAP.md)

## What to build

Read a log where dates appear as 2026-01-05, 05/01/2026 and Jan 5 2026, and print one ISO date per line.

## The dataset

**Data Science Job Salaries** · one CSV, 607 rows · CC0

Download: https://www.kaggle.com/datasets/ruchi798/data-science-job-salaries

Salaries in mixed currencies, experience levels as text, remote ratios: a good file for a command line tool that has to parse arguments and survive bad values.

## Acceptance criteria

- It handles all three formats over 50 lines, and a line it cannot parse goes to skipped.txt instead of crashing.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** CS50P week 6 File I/O and week 7 Regular Expressions.
- **DataCamp:** Introduction to Importing Data in Python, ch. 1 Introduction and flat files

## The code

`12.4-files-regular-expressions.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 12.4 in that day's entry in `daily/`. The dashboard counts ticks, not files.
