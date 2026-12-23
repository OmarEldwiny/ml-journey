# 12.5 Classes, and code that stays readable

**Stage 12 · Python from the ground up** · 11.6 h · block 12.5 of 6 · [in the roadmap](../../../ROADMAP.md)

## What to build

Wrap the report in a class Report with load(), summary() and write(). main() becomes 5 lines.

## The dataset

**Data Science Job Salaries** · one CSV, 607 rows · CC0

Download: https://www.kaggle.com/datasets/ruchi798/data-science-job-salaries

Salaries in mixed currencies, experience levels as text, remote ratios: a good file for a command line tool that has to parse arguments and survive bad values.

## Acceptance criteria

- You can add a second report type as a subclass without editing an existing line.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** CS50P week 8 Object-Oriented Programming and week 9 Et Cetera.
- **DataCamp:** Software Engineering Principles in Python, ch. 2 Writing a Python Module and ch. 3 Utilizing Classes

## The code

`12.5-classes-code-stays.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 12.5 in that day's entry in `daily/`. The dashboard counts ticks, not files.
