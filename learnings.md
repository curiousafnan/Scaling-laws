# Day 54 — Learnings

## Key concepts

**C ≈ 6ND.** About 2 operations per parameter per token forward (a multiply and an add per
weight) and about 4 backward (one gradient for the weights, one for the input). It is an
approximation: it leaves out attention scores, normalization, activations and optimizer updates.

**Why a compute-optimal size exists.** For a fixed budget, N and D trade off. Too many
parameters for the data → memorization. Too few → underfitting. Chinchilla puts the best
split at about 20 tokens per parameter.

**Calculator:** N_opt = √(C / 120), D_opt = 20 · √(C / 120).

**Unique tokens, not processed tokens.** Repeating Alice ten times gives ten times the token
exposures but no new information.

## Retrodicting Day 45

| | Value |
|---|---|
| Parameters | ~1.58M |
| Training text | ~170k characters |
| Tokens per parameter | ~0.108 |
| Chinchilla-optimal tokens for 1.58M parameters | ~31.6M |
| Shortfall | ~186× |

About 9 parameters per character of training text: enough capacity to store the text.
Observed: train 0.42, validation 3.18.

## Day 52: two conditions on the same text

| Measurement | Char (~1,100× short) | BPE (~3,100× short) |
|---|---|---|
| Best validation epoch | 5 | 3 |
| Val at best epoch (nats/token) | 1.654–1.664 | 4.289–4.350 |
| Val at final epoch (nats/token) | 1.93–2.01 | 6.86–7.05 |
| Final-epoch train (bpc, mean of 3 seeds) | 1.27 | 0.21 |
| Final-epoch validation (bpc, mean of 3 seeds) | 2.84 | 3.82 |
| **Final-epoch gap (bpc)** | **1.57** | **3.61** |

- The BPE run had 2.79× fewer unique tokens for the same parameters — exactly the characters-per-
  token ratio, since it is the same text.
- It peaked earlier, degraded far more after its peak (~2.6 vs ~0.3 nats/token), and ended with
  a gap 2.3× larger.
- The seed spread (about ±0.1 bpc) is far smaller than the gap between the two conditions.
- **BPE's final validation loss (6.86–7.05 nats/token) is at or above ln(1000) ≈ 6.91**, the
  loss of uniform guessing over its vocabulary. Confident memorization: train 0.21 bpc.
- At the **best** checkpoint, BPE and char are a tie: 2.374 vs 2.395 bpc, under 1%, at the edge
  of seed noise. Much of BPE's damage came from training past its best epoch.

**Strength of evidence:** two conditions on one dataset, three seeds each. Consistent with
Chinchilla, not a demonstration of it.

Char and BPE trained for the **same number of epochs**, so the final-epoch gaps are measured
under the same stopping rule.

## Where Chinchilla stops being useful at this scale

For the 41,152 BPE training tokens, Chinchilla's optimal model is 41,152 ÷ 20 ≈ **2,058
parameters**. The embedding table alone is 1,000 × 128 = **128,000**. A transformer that small
cannot be built with a useful vocabulary. The ratio was fitted on models of ~70M–16B parameters,
and these models are below that range.

What Day 52 needed was **more data**, not a smaller model: a 6.3M-parameter model wants about
126M tokens, roughly **2,500 Alice-sized books** of distinct text. That matches Day 52's
conclusion that data, not tokenization, was the bottleneck.

## Mistakes and how they were caught

1. **Counting additions in a linear layer:** counted only the bias adds at first, missing the
   adds that sum the products. Corrected with a 3-input example.
2. **Inconsistent parameter count:** Day 45 used as 1.5M in one place and 1.58M in another,
   giving 176× vs 186×. Fixed to 1.58M throughout.
3. **Mixed units in the first plot:** BPE gaps in nats per token next to char gaps in nats per
   character showed a ~6× difference instead of the real 2.3×. Fixed by converting to bits per
   character.
4. **Comparing gaps measured at different stopping points:** Day 45's gap was at the end of
   training; Day 52's best-epoch numbers were before overfitting. Comparisons now use the same
   rule within Day 52.

## Tool-assisted

- Understanding the derivation of the 6ND formula
- Deriving the compute-optimal model size and dataset size
- Implementing the compute calculator and engineered test
- Structuring the historical training-run CSV
- Calculating mean losses, bits per character and generalization gaps
- Implementing the logarithmic scatter plot
- Debugging command-line arguments, pytest discovery, missing files and CSV column mismatches
- Correcting the visualization's inconsistent loss units
- Writing the demonstration script

## My own contributions

- Understanding the relationship between inputs, outputs, weights and biases
- Deriving the forward-pass parameter count
- Recognizing that backpropagation requires approximately twice the forward-pass compute
- Providing the Day 52 experimental results from my previous training runs
- Making and examining predictions about data scarcity and overfitting
- Running the implementations locally and identifying errors

## Open items

- State the shared epoch count in the plot caption
- Day 45 per-epoch logs, if they exist, to add a best-epoch point
- Saturday paper: Kaplan (2020) and Chinchilla (2022), read back to back