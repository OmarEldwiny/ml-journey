# 2.6 Preprocessing for Machine Learning in Python

**Stage 2 · Data preparation, first pass** · 3.5 h · block 2.6 of 9 · [in the roadmap](../../../ROADMAP.md)

## What to build

Take the cleaned table and prepare it for a model: missing values, encoding, scaling, and a train/test split done before any of it.

## The dataset

**Medical Appointment No Shows** · 10.74 MB, 110,527 rows · CC BY-NC-SA 4.0

Download: https://www.kaggle.com/datasets/joniarroba/noshowappointments

Real dirt: two date columns, a neighbourhood column with missing values, ages of -1, and a target worth studying. Messy enough that the cleaning log has to be written.

## Acceptance criteria

- Every transformation happens inside a pipeline that can be fitted on the training rows alone.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** scikit-learn user guide, the preprocessing pages.
- **DataCamp:** Preprocessing for Machine Learning in Python, every chapter and every exercise (4 hours).

## The code

`2.6-preprocessing-machine-learning.py` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 2.6 in that day's entry in `daily/`. The dashboard counts ticks, not files.
