# 11.2 Calling a model in code

**Stage 11 · LLMs and applications** · 11.7 h · block 11.2 of 6 · [in the roadmap](../../../ROADMAP.md)

## What to build

A script with retries, a timeout, a token counter, and a cost line per call.

## The dataset

**Wikipedia Movie Plots** · 34,886 plot summaries · CC BY-SA 4.0

Download: https://www.kaggle.com/datasets/jrobischon/wikipedia-movie-plots

A text corpus you own a copy of, which is what retrieval needs: long documents, real questions, and no API key between you and the result.

## Acceptance criteria

- Kill the network mid-run: it retries twice, fails with a readable message, and the cost log is still right.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** Hugging Face LLM Course, ch. 2 and ch. 3: using a model from the Hub, and fine-tuning one.
- **DataCamp:** Working with the OpenAI API, all three chapters

## The code

`11.2-calling-model-code.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 11.2 in that day's entry in `daily/`. The dashboard counts ticks, not files.
