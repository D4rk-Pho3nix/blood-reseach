### balanced_accuracy

| method | bone_soft_tissue | breast_ovary | prostate |
|---|---|---|---|
| hospital_only | 0.7340±0.0161 | 0.7312±0.0225 | 0.8248±0.0175 |
| mixed_controls | 0.7381±0.0178 | 0.7107±0.0289 | 0.7896±0.0336 |
| outside_only | 0.5025±0.0018 | 0.4984±0.0014 | 0.4990±0.0008 |

<!-- audit tables, written by experiment/tables.py -->

### Datasets of the study

| Series | Samples | Cancer / cancer-free / other | Storage stated in the source paper | Normalisation | Blank values, % | Use |
| --- | --- | --- | --- | --- | --- | --- |
| GSE211692 [p009] | 16,190 | 9,921 / 6,245 / 24 | biobank and outside samples differ; temperatures in the papers below | internal controls | 0.00 | audit, training, miRBiT training set |
| GSE122497 [p837] | 5,531 | 566 / 4,965 / 0 | cancers -20 °C; hospital controls -20 °C; outside controls -80 °C | internal controls | 0.00 | audit, oesophagus index |
| GSE113486 [p838] | 972 | 872 / 100 / 0 | cancers -20 °C; outside controls -80 °C | internal controls | 0.00 | audit, bladder index |
| GSE113740 [p824] | 1,817 | 645 / 1,033 / 139 | cancers -20 °C; hospital controls -20 °C; outside controls -80 °C; cancers one week at 4 °C first; liver disease patients of Osaka -80 °C | internal controls | 0.00 | audit, liver index |
| GSE164174 [p797] | 2,934 | 1,517 / 1,417 / 0 | cancers -20 °C; hospital controls -20 °C; outside controls -80 °C | internal controls | 0.00 | audit, stomach index |
| GSE139031 [p841] | 580 | 240 / 314 / 26 | cancers -20 °C; hospital controls -20 °C; outside controls -80 °C | internal controls | 0.00 | audit, brain index |
| GSE106817 [p839] | 4,046 | 1,179 / 2,788 / 79 | cancers -20 °C; hospital controls -20 °C; outside controls -80 °C; biobank serum one week at 4 °C first | internal controls | 0.00 | audit, ovary index |
| GSE137140 [p793] | 3,924 | 1,746 / 2,178 / 0 | all -20 °C; conflicts with the papers above, see text | internal controls | 0.00 | audit, lung index |
| GSE112264 [p850] | 1,591 | 1,309 / 282 / 0 | cancers -20 °C; outside controls -80 °C | internal controls | 0.00 | audit |
| GSE73002 [p835] | 4,113 | 1,280 / 2,833 / 0 | breast cancer: 74 at -80 °C, 1,206 at -20 °C; benign breast disease -20 °C; other patients -80 °C | internal controls | 0.03 | one hospital, two routes |
| GSE59856 [p836] | 571 | 400 / 171 / 0 | all -80 °C, serum within a day | quantile | 0.02 | second campus |
| GSE201359 [p814] | 178 | 128 / 50 / 0 | all -80 °C, serum at once, at most 5 months | internal controls | 60.62 | external hospitals |

### From the sample map to the audited samples

| Step | Samples |
| --- | --- |
| Records with a cancer-free label in the sample map | 8,873 |
| Removed: no chip code | -282 |
| Removed: also labelled cancer or mixed | -29 |
| Removed: only in series outside the audit | -2,049 |
| Samples in the source audit | 6,513 |
| of these: Cancer hospital | 594 |
| of these: Yokohama clinic | 1,972 |
| of these: Geriatrics centre | 2,782 |
| of these: Source not stated | 1,165 |

### Cancer-free samples in the source audit and in the training experiment

| Source | Source audit | Only in the audit: not in GSE211692 | Only in the experiment | Training experiment |
| --- | --- | --- | --- | --- |
| Cancer hospital | 594 | 28 | 2 | 568 |
| Yokohama clinic | 1972 | 0 | 0 | 1972 |
| Geriatrics centre | 2782 | 213 | 0 | 2569 |

### Samples without a result because of blank values

| Model and group | Complete samples called cancer | Left out | Blanks counted against our claim |
| --- | --- | --- | --- |
| oesophagus, -80 °C cancers | 1/49 (2.0%; 0.1 to 10.9%) | 1 | 2/50 (4.0%; 0.5 to 13.7%) |
| liver, -80 °C cancers | 1/52 (1.9%; 0.0 to 10.3%) | 0 | 1/52 (1.9%; 0.0 to 10.3%) |
| stomach, -80 °C cancers | 0/50 (0.0%; 0.0 to 7.1%) | 0 | 0/50 (0.0%; 0.0 to 7.1%) |
| bladder, -80 °C cancers | 1/120 (0.8%; 0.0 to 4.6%) | 8 | 9/128 (7.0%; 3.3 to 12.9%) |
| miRBiT, GSE59856 cancers | 16/398 (4.0%; 2.3 to 6.4%) | 2 | 18/400 (4.5%; 2.7 to 7.0%) |
| miRBiT, GSE73002 -20 °C breast cancer | 1200/1205 (99.6%; 99.0 to 99.9%) | 1 | 1200/1206 (99.5%; 98.9 to 99.8%) |
| miRBiT, GSE73002 -80 °C breast cancer | 0/74 (0.0%; 0.0 to 4.9%) | 0 | 0/74 (0.0%; 0.0 to 4.9%) |
| breast 2016, GSE73002 -20 °C breast cancer | 1169/1205 (97.0%; 95.9 to 97.9%) | 1 | 1169/1206 (96.9%; 95.8 to 97.8%) |

### GSE73002 by scan period, with the overlap with the training collection of miRBiT

| Group | Samples | Also in GSE211692 | miRBiT | Breast 2016 |
| --- | --- | --- | --- | --- |
| Breast cancer, all, -20 °C | 1206 | 546 | 1200/1205 (99.6%; 99.0 to 99.9%) | 1169/1205 (97.0%; 95.9 to 97.9%) |
| Breast cancer, all, -80 °C | 74 | 0 | 0/74 (0.0%; 0.0 to 4.9%) | 64/74 (86.5%; 76.5 to 93.3%) |
| Breast cancer, May 2015, -20 °C | 175 | 174 | 175/175 (100.0%; 97.9 to 100.0%) | 162/175 (92.6%; 87.6 to 96.0%) |
| Breast cancer, May 2015, -80 °C | 55 | 0 | 0/55 (0.0%; 0.0 to 6.5%) | 45/55 (81.8%; 69.1 to 90.9%) |
| Breast cancer, 8 May 2015, -20 °C | 50 | 49 | 50/50 (100.0%; 92.9 to 100.0%) | 41/50 (82.0%; 68.6 to 91.4%) |
| Breast cancer, 8 May 2015, -80 °C | 7 | 0 | 0/7 (0.0%; 0.0 to 41.0%) | 3/7 (42.9%; 9.9 to 81.6%) |

### All entries of the external test on GSE201359

| Model | Cancers, Yokohama | Cancers, Kanagawa | Controls, Yokohama | Blank values in the inputs |
| --- | --- | --- | --- | --- |
| miRBiT (primary) | 0/87 (0.0%; 0.0 to 4.2%) | 0/41 (0.0%; 0.0 to 8.6%) | 0/50 (0.0%; 0.0 to 7.1%) | 0 |
| Lung 2020 | 6/87 (6.9%; 2.6 to 14.4%) | 0/41 (0.0%; 0.0 to 8.6%) | 0/50 (0.0%; 0.0 to 7.1%) | 0 |
| Four-microRNA model (rebuilt) | 0/87 (0.0%; 0.0 to 4.2%) | 0/41 (0.0%; 0.0 to 8.6%) | 0/50 (0.0%; 0.0 to 7.1%) | 52 |
| Own pair classifier | 5/87 (5.7%; 1.9 to 12.9%) | 0/41 (0.0%; 0.0 to 8.6%) | 4/50 (8.0%; 2.2 to 19.2%) | 79 |
| Mixed controls, attempt 1 | 0/87 (0.0%; 0.0 to 4.2%) | 0/41 (0.0%; 0.0 to 8.6%) | 0/50 (0.0%; 0.0 to 7.1%) | 276782 |
| Mixed controls, attempt 2 | 0/87 (0.0%; 0.0 to 4.2%) | 0/41 (0.0%; 0.0 to 8.6%) | 0/50 (0.0%; 0.0 to 7.1%) | 276782 |
| Outside only, attempt 1 | 1/87 (1.1%; 0.0 to 6.2%) | 1/41 (2.4%; 0.1 to 12.9%) | 3/50 (6.0%; 1.3 to 16.5%) | 276782 |
| Outside only, attempt 2 | 0/87 (0.0%; 0.0 to 4.2%) | 0/41 (0.0%; 0.0 to 8.6%) | 1/50 (2.0%; 0.1 to 10.6%) | 276782 |
| Hospital only, attempt 1 | 63/87 (72.4%; 61.8 to 81.5%) | 20/41 (48.8%; 32.9 to 64.9%) | 34/50 (68.0%; 53.3 to 80.5%) | 276782 |
| Hospital only, attempt 2 | 1/87 (1.1%; 0.0 to 6.2%) | 0/41 (0.0%; 0.0 to 8.6%) | 0/50 (0.0%; 0.0 to 7.1%) | 276782 |

### GSE211692 with the value distribution of GSE59856

| Index | Cancers found, -20 C route | Cancer hospital, cancer-free | Outside controls |
| --- | --- | --- | --- |
| Oesophagus | 555/566 (98.1%; 96.5 to 99.0%) | 155/568 (27.3%; 23.7 to 31.2%) | 79/4541 (1.7%; 1.4 to 2.2%) |
| Liver | 322/348 (92.5%; 89.2 to 95.1%) | 42/568 (7.4%; 5.4 to 9.9%) | 13/4541 (0.3%; 0.2 to 0.5%) |
| Stomach | 1374/1418 (96.9%; 95.9 to 97.7%) | 22/568 (3.9%; 2.4 to 5.8%) | 207/4541 (4.6%; 4.0 to 5.2%) |

### GSE59856 with the value distribution of GSE211692

| Index | Cancers found, -80 C route | Healthy volunteers called cancer |
| --- | --- | --- |
| Oesophagus | 0/23 (0.0%; 0.0 to 14.8%) | 0/122 (0.0%; 0.0 to 3.0%) |
| Liver | 1/33 (3.0%; 0.1 to 15.8%) | 0/122 (0.0%; 0.0 to 3.0%) |
| Stomach | 0/36 (0.0%; 0.0 to 9.7%) | 84/122 (68.9%; 59.8 to 76.9%) |

### Results counted by chip slide, -80 C route

| Model | Slides with a detected cancer | Upper 95% limit | AUC interval, whole slides drawn |
| --- | --- | --- | --- |
| Oesophagus | 1 of 13 | 36.0% | 0.90 to 0.97 |
| Liver | 1 of 15 | 31.9% | 0.85 to 0.94 |
| Stomach | 0 of 13 | 24.7% | 0.00 to 0.04 |
| Bladder | 1 of 40 | 13.2% | 0.32 to 0.52 |
| miRBiT, GSE73002 | 0 of 20 | 16.8% | not computed |

### Liver disease patients of GSE113740 called cancer

| Model | All | Chronic hepatitis | Cirrhosis |
| --- | --- | --- | --- |
| miRBiT | 101/139 (72.7%; 64.5 to 79.9%) | 43/46 (93.5%; 82.1 to 98.6%) | 58/93 (62.4%; 51.7 to 72.2%) |
| Lung 2020 | 22/139 (15.8%; 10.2 to 23.0%) | 1/46 (2.2%; 0.1 to 11.5%) | 21/93 (22.6%; 14.6 to 32.4%) |
| Oesophagus | 69/139 (49.6%; 41.1 to 58.2%) | 28/46 (60.9%; 45.4 to 74.9%) | 41/93 (44.1%; 33.8 to 54.8%) |
| Bladder | 13/139 (9.4%; 5.1 to 15.5%) | 1/46 (2.2%; 0.1 to 11.5%) | 12/93 (12.9%; 6.8 to 21.5%) |
| Liver | 9/139 (6.5%; 3.0 to 11.9%) | 3/46 (6.5%; 1.4 to 17.9%) | 6/93 (6.5%; 2.4 to 13.5%) |
| Stomach | 4/139 (2.9%; 0.8 to 7.2%) | 2/46 (4.3%; 0.5 to 14.8%) | 2/93 (2.2%; 0.3 to 7.6%) |
| Glioma | 5/139 (3.6%; 1.2 to 8.2%) | 3/46 (6.5%; 1.4 to 17.9%) | 2/93 (2.2%; 0.3 to 7.6%) |
| Ovary | 71/139 (51.1%; 42.5 to 59.6%) | 13/46 (28.3%; 16.0 to 43.5%) | 58/93 (62.4%; 51.7 to 72.2%) |
| Breast 2016 | 118/139 (84.9%; 77.8 to 90.4%) | 43/46 (93.5%; 82.1 to 98.6%) | 75/93 (80.6%; 71.1 to 88.1%) |

### Direction of the microRNAs of the bladder index

| microRNA | Weight | Own data, cancer / free | In cancer | GSE201359, cancer / free | In cancer |
| --- | --- | --- | --- | --- | --- |
| miR-6087 | -2.21832 | 11.48 / 11.86 | lower | 11.98 / 11.65 | higher |
| miR-6724-5p | 2.17809 | 10.81 / 10.27 | higher | 10.15 / 9.69 | higher |
| miR-3960 | -1.04605 | 14.79 / 15.10 | lower | 14.89 / 15.13 | lower |
| miR-1343-5p | -1.57609 | 9.82 / 10.38 | lower | 10.57 / 10.05 | higher |
| miR-1185-1-3p | 0.202966 | 8.74 / 7.27 | higher | 5.75 / 5.54 | higher |
| miR-6831-5p | 0.203839 | 6.10 / 5.30 | higher | 4.98 / 5.05 | lower |
| miR-4695-5p | -0.411172 | 8.29 / 8.09 | higher | 8.81 / 8.66 | higher |

### Printed formulas used without change

| Model | Index, log2 values | Constant | Called cancer if |
| --- | --- | --- | --- |
| Oesophagus | + 0.961037 miR-8073 - 0.962054 miR-6794-5p + 1.31647 miR-3196 - 1.0132 miR-6820-5p + 0.657628 miR-744-5p - 0.406723 miR-6799-5p | -9.799262 | index of 0 or more |
| Bladder | - 2.21832 miR-6087 + 2.17809 miR-6724-5p - 1.04605 miR-3960 - 1.57609 miR-1343-5p + 0.202966 miR-1185-1-3p + 0.203839 miR-6831-5p - 0.411172 miR-4695-5p | 34.7121 | index of 0 or more |
| Liver | + 0.200683 miR-320b + 1.83536 miR-6724-5p + 0.917188 miR-6877-5p - 0.180267 miR-4448 - 1.06578 miR-4749-5p + 0.81661 miR-663a - 1.2972 miR-4651 + 0.400051 miR-6885-5p | -17.7924 | index of 0 or more |
| Stomach | + 2.06054 miR-4257 - 1.25451 miR-6785-5p + 0.834875 miR-187-5p - 1.07189 miR-5739 | -4.4385 | index of 0 or more |
| Glioma | + 2.09406 miR-4763-3p + 1.35369 miR-1915-3p - 0.378659 miR-3679-5p | -32.11268 | index of 0 or more |
| Ovary | + 0.581 miR-320a + 0.691 miR-665 - 0.704 miR-3184-5p - 0.313 miR-6717-5p - 1.302 miR-4459 + 0.729 miR-6076 + 0.676 miR-3195 + 0.716 miR-1275 + 0.672 miR-3185 - 0.384 miR-4640-5p | -9.375 | index of 0 or more |
| Breast 2016 | + 0.25 miR-1246 + 0.49 miR-1307-3p - 1.06 miR-4634 + 1.89 miR-6875-5p + 0.31 miR-6861-5p | -13.94 | index of 0 or more |
| Lung 2020 | - 3.56049 miR-1268b + 1.99039 miR-6075 | 16.7999 | index of 0 or more |
| miRBiT | votes: miR-4258 > miR-4730; miR-663a > miR-1228-5p; miR-6787-5p > miR-6800-5p; miR-1469 > miR-1268a | none | 3 or 4 votes, or 2 votes including the first |

### Printed formulas applied to their own datasets, sensitivity / specificity

| Model | Cancers | Others | Published | Ours |
| --- | --- | --- | --- | --- |
| Oesophagus | 566 | 4965 | 0.960 / 0.980 | 0.977 / 0.984 |
| Bladder | 392 | 580 | 0.965 / 0.890 | 0.944 / 0.903 |
| Liver | 345 | 959 | 0.977 / 0.984 | 0.962 / 0.984 |
| Stomach | 1417 | 1417 | 0.983 / 0.977 | 0.989 / 0.965 |
| Glioma | 170 | 314 | 0.950 / 0.970 | 0.959 / 0.968 |
| Ovary | 320 | 2759 | 0.990 / 1.000 | 0.994 / 0.987 |
| Breast 2016 | 1206 | 1397 | 0.973 / 0.829 | 0.970 / 0.813 |
| Lung 2020 |  |  | 0.950 / 0.990 | 0.955 / 0.990 |

### Cancer-free samples called cancer, by source

| Model | Cancer hospital | Yokohama clinic | Geriatrics centre |
| --- | --- | --- | --- |
| miRBiT | 594/594 (100.0%; 99.4 to 100.0%) | 9/1972 (0.5%; 0.2 to 0.9%) | 9/2782 (0.3%; 0.1 to 0.6%) |
| Lung 2020 | 83/594 (14.0%; 11.3 to 17.0%) | 15/1972 (0.8%; 0.4 to 1.3%) | 105/2782 (3.8%; 3.1 to 4.6%) |
| Four-microRNA model (rebuilt) | 27/594 (4.5%; 3.0 to 6.5%) | 21/1972 (1.1%; 0.7 to 1.6%) | 19/2782 (0.7%; 0.4 to 1.1%) |

### Cancer-free samples of GSE211692 called cancer, by storage route

| Model | Cancer hospital, -20 C route | Outside, -80 C route |
| --- | --- | --- |
| Oesophagus | 49/568 (8.6%; 6.5 to 11.2%) | 65/4541 (1.4%; 1.1 to 1.8%) |
| Bladder | 24/568 (4.2%; 2.7 to 6.2%) | 291/4541 (6.4%; 5.7 to 7.2%) |
| Liver | 39/568 (6.9%; 4.9 to 9.3%) | 14/4541 (0.3%; 0.2 to 0.5%) |
| Stomach | 26/568 (4.6%; 3.0 to 6.6%) | 222/4541 (4.9%; 4.3 to 5.6%) |
| Glioma | 35/568 (6.2%; 4.3 to 8.5%) | 336/4541 (7.4%; 6.7 to 8.2%) |
| Ovary | 190/568 (33.5%; 29.6 to 37.5%) | 8/4541 (0.2%; 0.1 to 0.3%) |
| Breast 2016 | 477/568 (84.0%; 80.7 to 86.9%) | 933/4541 (20.5%; 19.4 to 21.8%) |

### Single-cancer models on cancers of the two storage routes

| Model | Cancers found, -20 C route | Cancers found, -80 C route | Cancer-free called cancer, -80 C route | AUC, -80 C route | Sensitivity at 95% specificity, -80 C route |
| --- | --- | --- | --- | --- | --- |
| Oesophagus | 553/566 (97.7%; 96.1 to 98.8%) | 1/49 (2.0%; 0.1 to 10.9%) | 1/150 (0.7%; 0.0 to 3.7%) | 0.94 (0.90 to 0.97) | 79.6% (32.7 to 89.8%) |
| Liver | 335/348 (96.3%; 93.7 to 98.0%) | 1/52 (1.9%; 0.0 to 10.3%) | 0/150 (0.0%; 0.0 to 2.4%) | 0.90 (0.85 to 0.94) | 63.5% (25.0 to 76.9%) |
| Stomach | 1403/1418 (98.9%; 98.3 to 99.4%) | 0/50 (0.0%; 0.0 to 7.1%) | 91/150 (60.7%; 52.4 to 68.5%) | 0.02 (0.01 to 0.03) | 0.0% (0.0 to 0.0%) |
| Bladder | 377/399 (94.5%; 91.8 to 96.5%) | 1/120 (0.8%; 0.0 to 4.6%) | 0/49 (0.0%; 0.0 to 7.3%) | 0.41 (0.33 to 0.50) | 12.5% (2.5 to 20.8%) |

### GSE73002, samples called cancer by storage route

| Model | Breast cancer, -20 C | Breast cancer, -80 C | Benign breast, -20 C | Prostate disease, -80 C |
| --- | --- | --- | --- | --- |
| miRBiT | 1200/1205 (99.6%; 99.0 to 99.9%) | 0/74 (0.0%; 0.0 to 4.9%) | 54/54 (100.0%; 93.4 to 100.0%) | 0/93 (0.0%; 0.0 to 3.9%) |
| Breast 2016 | 1169/1205 (97.0%; 95.9 to 97.9%) | 64/74 (86.5%; 76.5 to 93.3%) | 49/54 (90.7%; 79.7 to 96.9%) | 10/93 (10.8%; 5.3 to 18.9%) |

### miRBiT on GSE59856, all stored at -80 C

| Group | Called cancer |
| --- | --- |
| All cancers | 16/398 (4.0%; 2.3 to 6.4%) |
| Benign pancreatic or biliary tract diseases | 0/21 (0.0%; 0.0 to 16.1%) |
| Biliary tract cancer | 9/98 (9.2%; 4.3 to 16.7%) |
| Colon cancer | 0/50 (0.0%; 0.0 to 7.1%) |
| Esophagus cancer | 0/50 (0.0%; 0.0 to 7.1%) |
| Healthy control | 0/150 (0.0%; 0.0 to 2.4%) |
| Liver cancer | 1/52 (1.9%; 0.0 to 10.3%) |
| Pancreatic cancer | 6/98 (6.1%; 2.3 to 12.9%) |
| Stomach cancer | 0/50 (0.0%; 0.0 to 7.1%) |

### Gain in balanced accuracy, mixed controls minus outside only

| Unseen benign type | Attempt 1, fixed cut-off | Attempt 2, learned cut-off |
| --- | --- | --- |
| Prostate | 0.105 (0.088 to 0.124) | 0.291 (0.283 to 0.298) |
| Bone and soft tissue | 0.012 (0.006 to 0.018) | 0.236 (0.221 to 0.248) |
| Breast and ovary | 0.009 (-0.001 to 0.021) | 0.212 (0.186 to 0.238) |

### Shortcut risk of three attributes in GSE211692

| Attribute | Utility | Detectability, cancer-free | Detectability, cancer |
| --- | --- | --- | --- |
| Storage route | 0.788 | 0.995 | not defined |
| Sex | 0.011 | 0.126 | 0.050 |
| Age | 0.039 | 0.139 | 0.010 |
