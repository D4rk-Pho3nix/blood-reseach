# Storage audit of more published models (26 Dec 2026)

Hashed before any result of these models was computed. Follow-up to the storage test; not blind to the general pattern, because miRBiT results on the same datasets were seen.

## Background from the source papers
In the papers of the bladder, oesophagus, stomach, liver, ovary, glioma and lung datasets, cancers are stored at -20 C in the National Cancer Center Biobank, while geriatrics and Yokohama controls are stored at -80 C. Some models were trained with cancer-hospital benign controls stored at -20 C as well, others were not.

## Models, printed formulas, positive at index 0 or more
| Model | Formula | Own dataset | Published sensitivity / specificity used for the gate | -20 C cancer-free people in training |
|---|---|---|---|---|
| oesophagus | 0.961037 miR-8073 - 0.962054 miR-6794-5p + 1.31647 miR-3196 - 1.0132 miR-6820-5p + 0.657628 miR-744-5p - 0.406723 miR-6799-5p - 9.799262 | GSE122497 | 0.96 / 0.98 | 162 of 283 |
| bladder | -2.21832 miR-6087 + 2.17809 miR-6724-5p - 1.04605 miR-3960 - 1.57609 miR-1343-5p + 0.202966 miR-1185-1-3p + 0.203839 miR-6831-5p - 0.411172 miR-4695-5p + 34.7121 | GSE113486 | 0.965 / 0.89 (middle of the printed ranges 0.95 to 0.98 and 0.87 to 0.91) | 0 of 100 in the dataset; other cancers at -20 C were negatives |
| liver | 0.200683 miR-320b + 1.83536 miR-6724-5p + 0.917188 miR-6877-5p - 0.180267 miR-4448 - 1.06578 miR-4749-5p + 0.81661 miR-663a - 1.2972 miR-4651 + 0.400051 miR-6885-5p - 17.7924 | GSE113740 | 0.977 / 0.984 | about one third |
| stomach | 2.06054 miR-4257 - 1.25451 miR-6785-5p + 0.834875 miR-187-5p - 1.07189 miR-5739 - 4.4385 | GSE164174 | 0.983 / 0.977 | about one third |
| glioma | 2.09406 miR-4763-3p + 1.35369 miR-1915-3p - 0.378659 miR-3679-5p - 32.11268 | GSE139031 | 0.95 / 0.97 | half |
| ovary, model 1 | 0.581 miR-320a + 0.691 miR-665 - 0.704 miR-3184-5p - 0.313 miR-6717-5p - 1.302 miR-4459 + 0.729 miR-6076 + 0.676 miR-3195 + 0.716 miR-1275 + 0.672 miR-3185 - 0.384 miR-4640-5p - 9.375 | GSE106817 | 0.99 / 1.00 | a small part |
| breast 2016 | 0.25 miR-1246 + 0.49 miR-1307-3p - 1.06 miR-4634 + 1.89 miR-6875-5p + 0.31 miR-6861-5p - 13.94 | GSE73002, test part | 0.973 / 0.829 | trained on cancers at -80 C |

Left out: the sarcoma index (GSE124158 values do not match other copies, no -80 C sarcomas); the pancreas index (cancers and controls both at -80 C and built on GSE59856 itself).

## Gate
A model counts as reproduced if sensitivity and specificity on its whole own dataset are both within 0.05 of the published numbers. A model that fails is listed as failed and not used.

## Test 1: same cancer type, stored at -80 C
| Model | -80 C cancers | -80 C cancer-free people in the same dataset | -20 C cancers for comparison |
|---|---|---|---|
| oesophagus | 50, GSE59856 | 150 healthy, GSE59856 | GSE211692 |
| stomach | 50, GSE59856 | same | GSE211692 |
| liver | 52, GSE59856 | same | GSE211692 |
| bladder | 128 urothelial, GSE201359 | 50, GSE201359 | GSE211692 |

Marks per model from exact 95% intervals:
- **holds**: sensitivity at -80 C wholly above 50% and false-call rate wholly below 50%.
- **misses cancers at -80 C**: sensitivity wholly below 50%.
- **calls everyone cancer**: false-call rate wholly above 50%.
- otherwise inconclusive.

A fixed cut-off can fail only because datasets are normalised differently. So the AUC of the index inside the -80 C data is reported next to it, with a 95% bootstrap interval (2,000 draws, seed 0). An AUC interval wholly above 0.5 means that some cancer signal remains even if the cut-off fails.

## Test 2: cancer-free people, -20 C against -80 C (GSE211692, sample map)
Share called cancer among cancer-hospital benign patients (-20 C) and outside controls (-80 C), for every reproduced model. Difference with exact intervals per group. Benign patients also differ in disease, so this alone does not show a storage effect.

## Blank values
A sample with a blank in a model's microRNAs is left out of that model's rates and counted.

## Reported
Every model, whatever the result. No formula, cut-off or group is changed afterwards.
