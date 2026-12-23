# 2.2 Cleaning Data in Python

**Stage 2 · Data preparation, first pass** · 3.6 h · block 2.2 of 9 · [in the roadmap](../../../ROADMAP.md)

## What to build

On a dataset with real problems: diagnose before fixing, and log every fix as a line with its reason.

## The dataset

**Medical Appointment No Shows** · 10.74 MB, 110,527 rows · CC BY-NC-SA 4.0

Download: https://www.kaggle.com/datasets/joniarroba/noshowappointments

Real dirt: two date columns, a neighbourhood column with missing values, ages of -1, and a target worth studying. Messy enough that the cleaning log has to be written.

## Acceptance criteria

- Every dropped row has a written reason, and the count matches the log.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** pandas user guide, the pages on missing data and duplicates.
- **DataCamp:** Cleaning Data in Python, every chapter and every exercise (4 hours).

## The code

`2.2-cleaning-data-python.py` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 2.2 in that day's entry in `daily/`. The dashboard counts ticks, not files.
