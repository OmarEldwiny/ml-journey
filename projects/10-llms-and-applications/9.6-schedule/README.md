# 9.6 On a schedule

**Stage 9 · LLMs and applications** · 9.9 h · block 9.6 of 6 · [in the roadmap](../../../ROADMAP.md)

## What to build

A DAG that rebuilds the index nightly and logs the document count.

## Acceptance criteria

- You broke it on purpose with a bad path, and the DAG failed loudly instead of silently.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** Data Engineering Zoomcamp, the Airflow module.
- **DataCamp:** Introduction to Apache Airflow in Python, all four chapters

## The code

`9.6-schedule.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 9.6 in that day's entry in `daily/`. The dashboard counts ticks, not files.
