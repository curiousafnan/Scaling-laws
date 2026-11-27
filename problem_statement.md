# Day 54 — Scaling Laws: Problem Statement

## The problem

Training cost depends on two choices: the number of parameters **N** and the number of
training tokens **D**. Every token passes through every parameter, so compute grows with
N × D. For a fixed compute budget, the two trade off directly: a bigger model means fewer
tokens, and more tokens means a smaller model. What is the best split?

## Why the obvious approach fails

"Make the model bigger" is not always better. Day 45's MiniGPT had about 1.58M parameters and
170k characters of training text. It reached train loss 0.42 and validation loss 3.18: it
memorized. A model can be too big for its data.

| Split | What goes wrong |
|---|---|
| Too many parameters for the data | Memorization: train loss falls, validation loss does not |
| Too few parameters for the data | Underfitting: train and validation loss both plateau high |

## The shape of the fix

1. Training compute: **C ≈ 6 · N · D**
2. Chinchilla's compute-optimal ratio: **D ≈ 20 · N**
3. Combined: **N_opt = √(C / 120)**, **D_opt = 20 · √(C / 120)**

## How we will know it worked

The theory should **retrodict** our own runs: runs further from 20 tokens per parameter
should overfit sooner and more. If it doesn't, either the ratio is mis-stated or the runs
are not comparable.

## Requirements

- Compute-optimal calculator with an engineered test
- Table of own runs with validation loss: parameters, unique training tokens, losses
- Plot of tokens per parameter against the train/validation gap

## Compute declaration (Rule 17)

None. Analysis of existing runs only; no training.# Day 54 — Scaling Laws: Problem Statement

## The problem

Training cost depends on two choices: the number of parameters **N** and the number of
training tokens **D**. Every token passes through every parameter, so compute grows with
N × D. For a fixed compute budget, the two trade off directly: a bigger model means fewer
tokens, and more tokens means a smaller model. What is the best split?

## Why the obvious approach fails

"Make the model bigger" is not always better. Day 45's MiniGPT had about 1.58M parameters and
170k characters of training text. It reached train loss 0.42 and validation loss 3.18: it
memorized. A model can be too big for its data.

| Split | What goes wrong |
|---|---|
| Too many parameters for the data | Memorization: train loss falls, validation loss does not |
| Too few parameters for the data | Underfitting: train and validation loss both plateau high |

## The shape of the fix

1. Training compute: **C ≈ 6 · N · D**
2. Chinchilla's compute-optimal ratio: **D ≈ 20 · N**
3. Combined: **N_opt = √(C / 120)**, **D_opt = 20 · √(C / 120)**

## How we will know it worked

The theory should **retrodict** our own runs: runs further from 20 tokens per parameter
should overfit sooner and more. If it doesn't, either the ratio is mis-stated or the runs
are not comparable.

## Requirements

- Compute-optimal calculator with an engineered test
- Table of own runs with validation loss: parameters, unique training tokens, losses
- Plot of tokens per parameter against the train/validation gap

## Compute declaration (Rule 17)

None. Analysis of existing runs only; no training.