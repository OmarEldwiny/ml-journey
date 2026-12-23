# 9.2 Backprop, by hand

**Stage 9 · Deep learning** · 18.4 h · block 9.2 of 6 · [in the roadmap](../../../ROADMAP.md)

## What to build

Write a two layer net in numpy with manual gradients, train it on 5,000 MNIST rows, print the loss every epoch.

## The dataset

**Fashion-MNIST** · 70,000 images, 28x28, 22 MB test CSV · MIT

Download: https://www.kaggle.com/datasets/zalando-research/fashionmnist

Small enough to train a first network on a laptop, hard enough that 90% accuracy is a real result, and it is not MNIST digits.

## Acceptance criteria

- Your gradients match a numerical check to 1e-6, and the loss falls.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** DSFS ch. 18 Neural Networks; Karpathy's spelled-out intro to backpropagation, building micrograd, 2h25m.
- **DataCamp:** Nothing new: this is the section no course can do for you

## The code

`9.2-backprop-by-hand.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 9.2 in that day's entry in `daily/`. The dashboard counts ticks, not files.
