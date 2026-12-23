# 9.3 The same net in a framework

**Stage 9 · Deep learning** · 18.3 h · block 9.3 of 6 · [in the roadmap](../../../ROADMAP.md)

## What to build

Rebuild the 7.2 net in Keras and reach the same accuracy in fewer lines.

## The dataset

**Fashion-MNIST** · 70,000 images, 28x28, 22 MB test CSV · MIT

Download: https://www.kaggle.com/datasets/zalando-research/fashionmnist

Small enough to train a first network on a laptop, hard enough that 90% accuracy is a real result, and it is not MNIST digits.

## Acceptance criteria

- Same accuracy, and you can name the three lines that replaced your entire backward pass.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** DSFS ch. 19 Deep Learning; HOML3 ch. 10 and ch. 11, notebooks 10 and 11.
- **DataCamp:** Introduction to Deep Learning with Keras, ch. 1, ch. 2 and ch. 3

## The code

`9.3-same-net-framework.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 9.3 in that day's entry in `daily/`. The dashboard counts ticks, not files.
