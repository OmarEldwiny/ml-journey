# 10.5 Tracking and monitoring

**Stage 10 · Shipping and engineering** · 8.5 h · block 10.5 of 5 · [in the roadmap](../../../ROADMAP.md)

## What to build

Log three training runs in MLflow, compare them in the UI, then log one row per prediction request.

## The dataset

**Telco Customer Churn, served** · the model from section 7 · data files (c) original authors

Download: https://www.kaggle.com/datasets/blastchar/telco-customer-churn

Shipping is not a new dataset, it is the model you already built behind a URL. Deploying a model you have not evaluated would teach the wrong lesson.

## Acceptance criteria

- You can answer which run produced the deployed model from the registry, not from memory.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** Made With ML, the monitoring chapter.
- **DataCamp:** Introduction to MLflow, all four chapters

## The code

`10.5-tracking-monitoring.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 10.5 in that day's entry in `daily/`. The dashboard counts ticks, not files.
