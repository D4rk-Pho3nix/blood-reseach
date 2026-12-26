# Attempt 2, Retune A (26 Dec 2026)

**Verdict: PASS, 3 of 3** under the unchanged `success.json`. **Exploratory:** attempt 1 failed (1 of 3, `attempt-1.md`) and its scores on the same test samples had been seen before this redesign. Both attempts are reported.

Only change: a cut-off learned from training samples by leaving one control group out at a time (`retune-a-protocol.md`, hashed before the first learned cut-off).

| Unseen type | Outside only | Mixed | Gain | 95% interval by sample | Mixed sensitivity | Mixed specificity | Missed cancers per run (of 2,000) | False alarms per run |
|---|---|---|---|---|---|---|---|---|
| prostate | 0.499 | 0.790 | +0.291 | 0.283 to 0.298 | 0.612 | 0.967 | 775 | 7.7 of 230 |
| bone_soft_tissue | 0.503 | 0.738 | +0.236 | 0.221 to 0.248 | 0.627 | 0.849 | 745 | 42.2 of 279 |
| breast_ovary | 0.498 | 0.711 | +0.212 | 0.186 to 0.238 | 0.552 | 0.869 | 896 | 7.7 of 59 |

- Gain of the learned cut-off over 0.5 inside `mixed_controls`: +0.185, +0.225, +0.202; all intervals above 0.16.
- `hospital_only` with a learned cut-off: 0.825, 0.734, 0.731, so it beats mixed on prostate and breast_ovary. Its specificity on outside controls is 0.734, 0.600, 0.904, against 1.000 for mixed.
- Post hoc check (`results-secondary/cutoff-ceiling.json`): the best possible cut-off chosen on the test labels gives `outside_only` 0.608, 0.617, 0.572. The gain is therefore not only a cut-off problem of the comparison.
- Cost: 37% to 45% of cancers are missed. Not usable as a screening test.
- Learned cut-offs sit near 0.999 on the probability scale: the model's probabilities are not calibrated.
- AUC unchanged by design.
