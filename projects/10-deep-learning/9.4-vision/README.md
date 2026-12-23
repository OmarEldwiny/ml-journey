# 9.4 Vision

**Stage 9 · Deep learning** · 18.3 h · block 9.4 of 6 · [in the roadmap](../../../ROADMAP.md)

## What to build

Fine-tune a pretrained CNN on a small image set, under 5,000 images: freeze, then unfreeze the last block.

## The dataset

**Fashion-MNIST** · 70,000 images, 28x28, 22 MB test CSV · MIT

Download: https://www.kaggle.com/datasets/zalando-research/fashionmnist

Small enough to train a first network on a laptop, hard enough that 90% accuracy is a real result, and it is not MNIST digits.

## Acceptance criteria

- You beat the frozen baseline, and you can say how many images you would need for more.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** HOML3 ch. 14 Deep Computer Vision, notebook 14.
- **DataCamp:** Introduction to Deep Learning with Keras, ch. 4 Advanced Model Architectures

## The code

`9.4-vision.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 9.4 in that day's entry in `daily/`. The dashboard counts ticks, not files.
