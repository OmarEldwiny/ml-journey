# Stage 8 piece: A model card and a second look

**Stage 8 · Evaluation and experiments** · 5.2 h · gathers the 5 block projects below into one portfolio piece

## The dataset

**Credit Card Fraud Detection** · 150.83 MB, 284,807 rows, 0.172% fraud · Open Database

Download: https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud

The canonical example of a metric that lies: accuracy of 99.8% means nothing here. It is where calibration, thresholds and subgroup scores stop being theory.

## What has to exist

- A calibration curve and a subgroup table for the stage 5 model
- A model card with a real failure section
- One concrete change you would make with more data, and why

## Check it yourself

Give the card to someone who did not build the model and ask them to name a case it should not be used for.

## What it carries into the next stage

The failure section becomes the monitoring plan in stage 8.

## The block projects it gathers

- [8.1 What makes a model good](../8.1-what-makes-model)
- [8.2 Metrics you can compute by hand](../8.2-metrics-you-can)
- [8.3 Calibration and subgroups](../8.3-calibration-subgroups)
- [8.4 A/B tests, from design to decision](../8.4-b-tests-from)
- [8.5 The model card](../8.5-model-card)

## Writing it up

This folder's README is the write-up: the question, the data, what you did, what it got wrong, and how to run it. The block projects stay as they are underneath it; this piece is the one you show someone.
