# Day 54 — Approach

## Deriving C ≈ 6ND from one layer

Take one `nn.Linear(128, 128)` and one token.

**Parameters:** 128 × 128 weights + 128 biases = **16,512**.

**Forward pass:** each output sums 128 products plus a bias.

```
multiplies: 128 × 128 = 16,384
adds:       128 per output (127 to sum + 1 bias) × 128 = 16,384
total ≈ 32,768  →  ≈ 2 operations per parameter per token
```

**Backward pass:** the layer receives the gradient of the loss with respect to its output
and computes two gradients, each shaped like the forward pass.

| Gradient | Why | Operations |
|---|---|---|
| Weights | so the optimizer can update them | 16,384 multiplies + 16,384 adds |
| Input | so the gradient flows to the previous layer | 16,384 multiplies + 16,384 adds |
| Bias | | 128 adds |

```
total = 65,664  →  ≈ 4 operations per parameter per token
```

**Training ≈ 2 + 4 = 6 operations per parameter per token**, so for the whole run:

```
C ≈ 6 · N · D
```

Generation runs only the forward pass: about **2N** per generated token.

**Left out of the approximation:** attention scores (they grow with sequence length, not
with parameters), normalization, activations and optimizer updates.

## The compute-optimal calculator

```
C = 6 · N · D  and  D = 20 · N   →   C = 120 · N²
N_opt = √(C / 120)
D_opt = 20 · √(C / 120)
```

**Precedence trap:** in Python, `(c / 120) ** 1/2` evaluates as `((c / 120) ** 1) / 2`,
which returns C/240 with no error. The implementation uses `math.sqrt`.

## Tests

- **Exact value:** C = 120 × 10¹² must give N = 10⁶ and D = 2 × 10⁷; and 6·N·D must equal C
- **Square-root scaling:** 4× the compute must give 2× N and 2× D
- **Invalid budgets:** 0, −1, ∞ and NaN raise `ValueError`

## Data: which runs, and why

Only runs with a **validation loss** can show a train/validation gap. Validation splits
became mandatory at Day 46, and Days 46–50 trained nothing, so the comparison uses Day 52:

| Run | Parameters | Unique training tokens | Tokens per parameter |
|---|---|---|---|
| Char, 3 seeds | ~6.3M | 114,688 characters (3,584 windows × 32) | ~0.018 |
| BPE, 3 seeds | ~6.3M | 41,152 BPE tokens (1,286 windows × 32) | ~0.0065 |

Windows use stride = block size (Day 52 window rule), so these are unique tokens.

**Unique vs processed:** Chinchilla counts unique tokens. Running ten epochs over the same
text multiplies the tokens processed, not the tokens learned from.

## Making the losses comparable

Char losses are nats per character; BPE losses are nats per token. Both are converted to
bits per character:

```
bits per character = loss ÷ ln 2 ÷ characters per token
```

Characters per token: 1 for char; 2.79 for BPE training text, 2.63 for BPE validation text.

## Caveat on scale

Chinchilla fitted the 20-tokens-per-parameter ratio on models of about 70M–16B parameters.
These models are about 6M, outside that range, so the ratio is used as a guide here, not a
law.