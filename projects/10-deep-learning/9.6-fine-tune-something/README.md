# 9.6 Fine-tune something real

**Stage 9 · Deep learning** · 18.3 h · block 9.6 of 6 · [in the roadmap](../../../ROADMAP.md)

## What to build

Fine-tune a small pretrained model for Arabic sentiment, holding out a test set you never touch until the end.

## The dataset

**Fashion-MNIST** · 70,000 images, 28x28, 22 MB test CSV · MIT

Download: https://www.kaggle.com/datasets/zalando-research/fashionmnist

Small enough to train a first network on a laptop, hard enough that 90% accuracy is a real result, and it is not MNIST digits.

## Acceptance criteria

- You report a test number, a confusion matrix, and the ten rows it got most wrong.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** Hugging Face Transformers course, ch. 1 to ch. 3.
- **DataCamp:** Feature Engineering for NLP in Python, ch. 3 N-Gram models

## The code

`9.6-fine-tune-something.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 9.6 in that day's entry in `daily/`. The dashboard counts ticks, not files.
