# 9.5 Sequences and attention

**Stage 9 · Deep learning** · 15.6 h · block 9.5 of 6 · [in the roadmap](../../../ROADMAP.md)

## What to build

Train a character level model on Arabic text, sample from it, then implement one attention head yourself.

## The dataset

**Fashion-MNIST** · 70,000 images, 28x28, 22 MB test CSV · MIT

Download: https://www.kaggle.com/datasets/zalando-research/fashionmnist

Small enough to train a first network on a laptop, hard enough that 90% accuracy is a real result, and it is not MNIST digits.

## Acceptance criteria

- The samples look like the language, and you can draw the shape of every tensor in attention.
- It runs from a clean start: nothing left over from an earlier run, no manual step in the middle.
- This folder's README says what it does and how to run it, in enough detail that someone else can.

## Inputs

- **Read or watch:** HOML3 ch. 15 Processing Sequences and ch. 16 NLP with RNNs and Attention, notebooks 15 and 16; Karpathy's Let's build GPT.
- **DataCamp:** Feature Engineering for NLP in Python, ch. 2 Text preprocessing, POS and NER, and ch. 4 TF-IDF and similarity

## The code

`9.5-sequences-attention.ipynb` sits next to this file. Keep the data small enough to commit, or download it from a URL in the first cell.

## Ticking it

When the acceptance criteria are true, tick block 9.5 in that day's entry in `daily/`. The dashboard counts ticks, not files.
