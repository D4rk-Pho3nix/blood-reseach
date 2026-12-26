# Attempt 1: official result (26 Dec 2026)

**Verdict: FAIL, 1 of 3 unseen benign types won.** Rule: `success.json`, unchanged since it was locked.

| Unseen type | Balanced accuracy gain | 95% interval by sample | Won | AUC gain (planned secondary measure) |
|---|---|---|---|---|
| prostate | +0.105 | 0.088 to 0.124 | yes | +0.269 (0.615 to 0.884) |
| bone_soft_tissue | +0.012 | 0.006 to 0.018 | no | +0.178 (0.640 to 0.818) |
| breast_ovary | +0.009 | -0.001 to 0.021 | no | +0.236 (0.542 to 0.778) |

- AUC gain is positive in 20 of 20 seeds, for all three types, in all 7 algorithm or preprocessing versions compared. AUC was saved for every unit from the start but is not the locked measure.
- Reading: mixed controls improve the ranking, but the fixed 0.5 cut-off still calls most cancer-free patients of an unseen benign type cancer (specificity 0.25, 0.04, 0.04).
- `hospital_only` scored higher than `mixed_controls` on all three types and called 88% to 97% of outside controls cancer.
- 19 chips carry both a cancer and a cancer-free label somewhere. Leaving them out of the test changes no gain by more than 0.001; they fill at most 14 of 20,000 training places per type.
- Audit count for the cancer hospital is 594, not the earlier 611: 17 samples also carry a mixed or cancer label.
- GSE201359 not downloaded, not opened. The final test waits for the decision on a redesign.
