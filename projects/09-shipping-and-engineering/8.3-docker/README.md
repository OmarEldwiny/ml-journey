# 8.3 Docker

**Stage 8 · Shipping and engineering** · 8.5 h · block 8.3 of 5 · [in the roadmap](../../../ROADMAP.md)

## What to build

A Dockerfile for the API. docker run -p 8000:8000 and the same curl works.

## Acceptance criteria

- The image builds on a machine that has never seen your virtualenv.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** Docker's Get Started, parts 1 to 3.
- **DataCamp:** Introduction to Docker, ch. 1 Using Docker Containers and ch. 2 Writing Your Own Docker Images

## The code

`8.3-docker.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 8.3 in that day's entry in `daily/`. The dashboard counts ticks, not files.
