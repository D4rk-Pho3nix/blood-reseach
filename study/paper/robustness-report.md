# Follow-up checks of the storage-route finding: results (26 Dec 2026)

Plan `robustness-plan.md`, hashed first. Everything here is exploratory. Results: `results-secondary/robustness.json`.

## A. The 2016 breast cancer model is real counter-evidence
| People | Storage | Called cancer | 95% interval |
|---|---|---|---|
| Breast cancer (its training cancers) | -80 C | 64 of 74 (86.5%) | 76.5 to 93.3% |
| Breast cancer (its test cancers) | -20 C | 1,169 of 1,205 (97.0%) | 95.9 to 97.9% |
| Benign breast disease | -20 C | 49 of 54 (90.7%) | 79.7 to 96.9% |
| Prostate disease | -80 C | 10 of 93 (10.8%) | 5.3 to 18.9% |
| Other cancers, GSE59856 | -80 C | 170 of 399 (42.6%) | 37.7 to 47.6% |
| Benign pancreatic or biliary disease, GSE59856 | -80 C | 11 of 21 | 29.8 to 74.3% |
| Healthy, GSE59856 | -80 C | 2 of 150 (1.3%) | 0.2 to 4.7% |

Both planned readings apply: it detects breast cancer in both storage routes, and its false alarms among people without breast cancer follow the storage route. The -80 C cancers are its training samples, so 86.5% is optimistic.
It is the only audited single-cancer model trained on cancers stored at -80 C. That may explain the difference; one model cannot prove it.

## B. Internal-control normalisation does not explain the failures
| Model | Cancers found at -80 C, as published | After re-centring on the internal controls | Cancer-free called cancer after re-centring |
|---|---|---|---|
| Oesophagus | 1 of 49 | 1 of 49 | 0 of 150 |
| Liver | 1 of 52 | 1 of 52 | 0 of 150 |
| Stomach | 0 of 50 | 0 of 50 | 87 of 150 |
| Bladder | 1 of 120 | 1 of 120 | 0 of 49 |

Correction of an earlier limit: GSE201359 already has the same internal-control normalisation as the models' data (level 10.9 against 10.8, no spread). GSE59856 was processed differently; a constant per sample does not undo quantile normalisation.

## C. Threshold or ranking
| Model | AUC, -80 C | Sensitivity at 95% specificity, cut-off set on the test data | Label |
|---|---|---|---|
| Oesophagus | 0.94 (0.90 to 0.97) | 79.6% (32.7 to 89.8%) | ranking kept, threshold does not transfer |
| Liver | 0.90 (0.85 to 0.94) | 63.5% (25.0 to 76.9%) | ranking kept, threshold does not transfer |
| Bladder | 0.41 (0.33 to 0.50) | 12.5% (2.5 to 20.8%) | ranking not kept |
| Stomach | 0.02 (0.01 to 0.03) | 0% | ranking not kept, reversed |

## D. Training overlap
Cancers of GSE211692 outside the model's own dataset: oesophagus 0, liver 3, stomach 1, bladder 8, ovary 8. All below the planned minimum of 20, so no overlap-free -20 C rate can be computed. GEO does not mark the training samples. The papers' own validation sensitivities stand in: oesophagus 0.96, liver 0.977, stomach 0.996, bladder 0.95 to 0.98 (range over training and validation).
