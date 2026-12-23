# 11.3 Embeddings and a vector store

**Stage 11 · LLMs and applications** · 11.7 h · block 11.3 of 6 · [in the roadmap](../../../ROADMAP.md)

## What to build

Embed 100 of your documents, store them, and retrieve the top 3 for 10 questions you know the answers to.

## The dataset

**Wikipedia Movie Plots** · 34,886 plot summaries · CC BY-SA 4.0

Download: https://www.kaggle.com/datasets/jrobischon/wikipedia-movie-plots

A text corpus you own a copy of, which is what retrieval needs: long documents, real questions, and no API key between you and the result.

## Acceptance criteria

- For 7 of the 10, the right document is in the top 3.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** LLM Zoomcamp, Module 2: Vector Search. Build an index by hand before you touch a vector database.
- **DataCamp:** Introduction to Embeddings with the OpenAI API, all three chapters

## The code

`11.3-embeddings-vector-store.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 11.3 in that day's entry in `daily/`. The dashboard counts ticks, not files.
