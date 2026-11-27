# Day 54 — Scaling Laws

How big should a model be for a given compute budget? Derives the training-compute formula
from one linear layer, builds a Chinchilla compute-optimal calculator, and tests the theory
against my own Day 52 runs.

## Quick start

```bash
python compute.py 120e12          # N_opt = 1,000,000   D_opt = 20,000,000
python -m pytest tests/ -v        # 6 tests
python demo.py                    # calculator applied to the Day 52 model
```

## The math

```
Training compute:        C ≈ 6 · N · D      (2 forward + 4 backward per parameter per token)
Chinchilla ratio:        D ≈ 20 · N
Compute-optimal:         N_opt = √(C / 120)     D_opt = 20 · √(C / 120)
```

## Tests

| Test | Checks |
|---|---|
| `test_engineered_budget` | C = 120 × 10¹² → N = 10⁶, D = 2 × 10⁷, and 6·N·D = C |
| `test_scaling` | 4× compute → 2× N and 2× D |
| `test_invalid_budget` | 0, −1, ∞, NaN raise `ValueError` |

## Results: Day 52, same text, ~6.3M parameters, 3 seeds each

| | Char | BPE |
|---|---|---|
| Unique training tokens | 114,688 | 41,152 |
| Tokens per parameter | ~0.018 | ~0.0065 |
| Short of Chinchilla's 20 | ~1,100× | ~3,100× |
| Best validation epoch | 5 | 3 |
| Final-epoch train / val (bits per char) | 1.27 / 2.84 | 0.21 / 3.82 |
| **Final-epoch gap (bits per char)** | **1.57** | **3.61** |

Both trained for the same number of epochs. The run further from Chinchilla peaked earlier and
ended with a gap 2.3× larger. Seed spread
is about ±0.1 bpc. Two conditions on one dataset: consistent with Chinchilla, not a proof.

## Key insight

For 41,152 tokens, Chinchilla's optimal model has about 2,000 parameters — smaller than the
128,000-parameter embedding table alone. At this scale the ratio can't be met by shrinking the
model. The model needed more data: about 126M tokens, or roughly 2,500 Alice-sized books.