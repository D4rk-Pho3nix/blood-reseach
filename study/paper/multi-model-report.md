# Storage audit of seven more published models (26 Dec 2026)

Plan `multi-model-plan.md`, hashed before any of these results. Results: `results-secondary/multi-model.json`. All seven printed formulas reproduce their published accuracy within 0.05.

## Test 1: same cancer type, two storage routes, unchanged formula and cut-off
| Model | Cancers found, -20 C (GSE211692, mostly the models' own data) | Cancers found, -80 C | Cancer-free called cancer, -80 C | AUC inside the -80 C data (95% interval) |
|---|---|---|---|---|
| Oesophagus | 553 of 566 (97.7%) | **1 of 49** | 1 of 150 | 0.94 (0.90 to 0.97) |
| Liver | 335 of 348 (96.3%) | **1 of 52** | 0 of 150 | 0.90 (0.85 to 0.94) |
| Stomach | 1,403 of 1,418 (98.9%) | **0 of 50** | 91 of 150 | 0.02 (0.01 to 0.03), reversed |
| Bladder | 377 of 399 (94.5%) | **1 of 120** | 0 of 49 | 0.41 (0.33 to 0.50) |

Mark for all four: misses cancers at -80 C. The stomach index also has the mark for false alarms: 91 of 150 volunteers, interval 52.4 to 68.5%. Blank values left out 1 oesophagus and 8 bladder cancers and 1 control.

## Test 2: cancer-free people called cancer in GSE211692
| Model | Cancer-hospital benign patients, -20 C (568) | Outside controls, -80 C (4,541) |
|---|---|---|
| Breast 2016 | 477 (84.0%) | 933 (20.5%) |
| Ovary | 190 (33.5%) | 8 (0.2%) |
| Oesophagus | 49 (8.6%) | 65 (1.4%) |
| Liver | 39 (6.9%) | 14 (0.3%) |
| Glioma | 35 (6.2%) | 336 (7.4%) |
| Stomach | 26 (4.6%) | 222 (4.9%) |
| Bladder | 24 (4.2%) | 291 (6.4%) |

## Reading
1. Four of four testable single-cancer models, and miRBiT, lose nearly all sensitivity on the -80 C samples.
2. Models trained with many -20 C cancer-free patients (glioma, stomach, oesophagus, liver) call few benign patients cancer. So training controls protect against false alarms from storage, but did not protect against missed cancers at -80 C.
3. Oesophagus and liver still rank -80 C cancers above healthy volunteers. Part of their failure is the fixed cut-off, not loss of all signal. But those cancers come from a hospital and the volunteers from a company, so this AUC may itself reflect source.

## What the storage route contains
The liver (32025611) and ovary (30333487) papers state that National Cancer Center Biobank serum was kept at 4 C for one week and then at -20 C. The route is therefore a week in the refrigerator plus a -20 C freezer, and the two cannot be told apart. Reports must say "storage route", not "-20 C".

## Limits
- GSE59856 was normalised differently (quantile). GSE201359 was not; the first version of this line was wrong (`robustness-report.md`). For the three models tested in GSE59856, normalisation and storage route cannot be fully separated; re-centring on the internal controls changed no count of detected cancers. miRBiT does not have this problem: it only compares microRNAs inside a sample.
- The -20 C sensitivities include each model's own training samples.
- -20 C and -80 C samples come from different campuses, hospitals and years. Only GSE73002 compares inside one hospital.
- Follow-up analysis: the miRBiT pattern was known when the plan was written.
