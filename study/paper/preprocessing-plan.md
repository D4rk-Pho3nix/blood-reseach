# Extra preprocessing plan (26 Dec 2026)

Requested by the user on 26 Dec 2026. Written after the 180 main training units had started and some result files existed. The owner chat had not opened any score when this was written; the build session had. Secondary analysis only: it cannot change `success.json`, the main result or the verdict.

## Already in the main experiment
Maker's normalisation (three internal control microRNAs, log2), one record per physical sample, 139 conflicting exosome samples removed, mixed brain group removed, standardisation learned on training data only, no slide in both training and test.

## Added, three fixed variants
| Name | What it does | Why |
|---|---|---|
| `rank` | Replace each sample's values by their ranks within that sample, scaled 0 to 1 | Removes overall brightness differences between chips; needs no other samples |
| `quantile` | Map each sample to the average training distribution | Common array normalisation |
| `filter_rank` | Keep the 211 microRNAs highest in training data, then rank within the sample | Drops microRNAs near background |

## Rules
- Same 3 arms, 3 held-out types, 20 seeds, same splits and same logistic regression: 540 units.
- Everything learned from training data only. Test samples never influence it. No label or hospital is used by a preprocessing step.
- No other variants are added after results are seen. No tuning.
- All three are reported next to the main result, better or worse, with sensitivity, specificity, balanced accuracy and a sample-level interval.
- Hospital correction (ComBat and similar) is not added here: every cancer comes from one hospital, so removing the hospital can remove or invent the cancer signal (p235, p388). CORAL covers this question as a secondary method.
- Not used in the final test.
