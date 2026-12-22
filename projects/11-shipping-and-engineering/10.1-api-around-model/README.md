# 10.1 An API around the model

**Stage 10 · Shipping and engineering** · 8.5 h · block 10.1 of 5 · [in the roadmap](../../../ROADMAP.md)

## What to build

POST /predict with a pydantic input model, a 422 on bad input, and a /health endpoint.

## The dataset

**Telco Customer Churn, served** · the model from section 7 · data files (c) original authors

Download: https://www.kaggle.com/datasets/blastchar/telco-customer-churn

Shipping is not a new dataset, it is the model you already built behind a URL. Deploying a model you have not evaluated would teach the wrong lesson.

## Acceptance criteria

- A curl with a wrong field returns a readable 422, not a 500.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** FastAPI tutorial, the first ten sections, in order.
- **DataCamp:** Software Engineering Principles in Python, ch. 2 Writing a Python Module

## The code

`10.1-api-around-model.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 10.1 in that day's entry in `daily/`. The dashboard counts ticks, not files.
