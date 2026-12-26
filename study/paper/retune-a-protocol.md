# Retune A protocol (26 Dec 2026)

Written after attempt 1 failed (1 of 3) and before any learned cut-off was computed. The user typed the choice. This is the only redesign. A second fail ends the main claim.

## Status of this analysis
Exploratory. The attempt 1 scores of the same test samples had been seen, including the AUC and the specificity at 0.5. Both attempts are reported. This is not independent confirmation.

## The one change
The cut-off of 0.5 is replaced by a cut-off learned from the training samples. Everything else is attempt 1: data, exclusions, 60 splits, 20 seeds, three arms, all microRNAs, preprocessing, logistic regression and its settings. The final models and their test scores are the saved ones of attempt 1, so the AUC cannot change.

## How the cut-off is learned, the same in every arm
1. Control groups are the known groups inside the training controls: each benign type of the cancer hospital, Yokohama, geriatrics. `mixed_controls` has four groups, `outside_only` two, `hospital_only` two.
2. Leave one control group out. For K groups, the training cancers are divided at random by slide into K parts (seeded by split seed and held-out type).
3. In round k the model is fitted without group k and without cancer part k. Training samples that share a slide with the left-out samples are also dropped. The left-out samples are scored. Every training sample gets one score from a model that did not see it, its group (controls) or its slide.
4. The cut-off is the value that gives the highest average of (a) sensitivity and (b) the LOWEST specificity among the control groups. The lowest is used because an unseen disease may be as hard as the hardest known group.
5. If several cut-offs tie, the middle of the longest run of tied candidates on the log-odds scale is used; if runs are equally long, the lowest run.
6. The model is not refitted with other settings. The cut-off is applied to the saved test scores.

The unseen benign type plays no part in any step.

## Judged by
- `success.json`, unchanged: `mixed_controls` against `outside_only`, both with learned cut-offs, gain at least 0.05 in balanced accuracy, 20 seeds, all three types.
- Next to it, without influence on the verdict: 95% interval by physical sample, sensitivity, specificity, specificity on outside controls, AUC, average number of missed cancers and false alarms, the learned cut-offs, and `mixed_controls` with the learned cut-off against `mixed_controls` at 0.5.
- A gain whose interval by sample includes zero is not described as shown, even if the locked rule counts it as won.

## Not allowed
No second cut-off rule, no other algorithm or preprocessing with a learned cut-off, no change after results are seen. GSE201359 stays unopened until the final-test protocol is hashed.
