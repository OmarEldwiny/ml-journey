# 2.3 Working with Dates and Times in Python

**Stage 2 · Data preparation, first pass** · 3.6 h · block 2.3 of 9 · [in the roadmap](../../../ROADMAP.md)

## What to build

Parse a column with two date formats and a time zone, then resample one metric by week and by month.

## The dataset

**Medical Appointment No Shows** · 10.74 MB, 110,527 rows · CC BY-NC-SA 4.0

Download: https://www.kaggle.com/datasets/joniarroba/noshowappointments

Real dirt: two date columns, a neighbourhood column with missing values, ages of -1, and a target worth studying. Messy enough that the cleaning log has to be written.

## Acceptance criteria

- You can say what happens to the weekly numbers when the clocks change.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** pandas user guide, the time series pages on parsing and resampling.
- **DataCamp:** Working with Dates and Times in Python, every chapter and every exercise (4 hours).

## The code

`2.3-working-dates-times.py` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 2.3 in that day's entry in `daily/`. The dashboard counts ticks, not files.
