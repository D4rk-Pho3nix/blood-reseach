### balanced_accuracy

| method | bone_soft_tissue | breast_ovary | prostate |
|---|---|---|---|
| hospital_only | 0.7340±0.0161 | 0.7312±0.0225 | 0.8248±0.0175 |
| mixed_controls | 0.7381±0.0178 | 0.7107±0.0289 | 0.7896±0.0336 |
| outside_only | 0.5025±0.0018 | 0.4984±0.0014 | 0.4990±0.0008 |

<!-- audit tables, written by experiment/tables.py -->

### Datasets of the study

| Series | Samples | Cancer / cancer-free / other | Storage stated in the source paper | Blank values, % | Use |
| --- | --- | --- | --- | --- | --- |
| GSE211692 [p009, p856] | 16,190 | 9,921 / 6,245 / 24 | as in the papers below | 0.00 | audit, training, miRBiT training set, reverse test |
| GSE122497 [p837, p857] | 5,531 | 566 / 4,965 / 0 | biobank pattern | 0.00 | audit, oesophagus index |
| GSE113486 [p838, p858] | 972 | 872 / 100 / 0 | cancers -20 °C; outside controls -80 °C | 0.00 | audit, bladder index |
| GSE113740 [p824, p859] | 1,817 | 645 / 1,033 / 139 | biobank pattern; cancers one week at 4 °C first; liver disease patients of Osaka -80 °C | 0.00 | audit, liver index |
| GSE164174 [p797, p860] | 2,934 | 1,517 / 1,417 / 0 | biobank pattern | 0.00 | audit, stomach index |
| GSE139031 [p841, p861] | 580 | 240 / 314 / 26 | biobank pattern | 0.00 | audit, brain index |
| GSE106817 [p839, p862] | 4,046 | 1,179 / 2,788 / 79 | biobank pattern; biobank serum one week at 4 °C first | 0.00 | audit, ovary index |
| GSE137140 [p793, p863] | 3,924 | 1,746 / 2,178 / 0 | all -20 °C; conflicts with the papers above, see text | 0.00 | audit, lung index |
| GSE112264 [p850, p864] | 1,591 | 1,309 / 282 / 0 | biobank pattern | 0.00 | audit |
| GSE73002 [p835, p865] | 4,113 | 1,280 / 2,740 / 93 | breast cancer: 74 at -80 °C, 1,206 at -20 °C; benign breast disease -20 °C; other patients -80 °C | 0.03 | one hospital, two routes |
| GSE59856 [p836, p866] | 571 | 400 / 171 / 0 | all -80 °C, serum within a day | 0.02 | second campus, reverse test |
| GSE201359 [p814, p867] | 178 | 128 / 50 / 0 | all -80 °C, serum at once, at most 5 months | 60.62 | external hospitals |

### From the sample map to the audited samples

| Step | Samples |
| --- | --- |
| Records with a cancer-free label in the sample map | 8,873 |
| Removed: no chip code | -282 |
| Removed: also labelled cancer or mixed | -29 |
| Removed: only in series outside the audit | -1,956 |
| Removed: prostate cancer and benign disease under one label (GSE73002) | -93 |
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
| Breast cancer, September 2014, -20 °C | 10 | 0 | 10/10 (100.0%; 69.2 to 100.0%) | 10/10 (100.0%; 69.2 to 100.0%) |
| Breast cancer, September 2014, -80 °C | 19 | 0 | 0/19 (0.0%; 0.0 to 17.6%) | 19/19 (100.0%; 82.4 to 100.0%) |
| Breast cancer, May 2015, -20 °C | 175 | 174 | 175/175 (100.0%; 97.9 to 100.0%) | 162/175 (92.6%; 87.6 to 96.0%) |
| Breast cancer, May 2015, -80 °C | 55 | 0 | 0/55 (0.0%; 0.0 to 6.5%) | 45/55 (81.8%; 69.1 to 90.9%) |
| Breast cancer, 8 May 2015, -20 °C | 50 | 49 | 50/50 (100.0%; 92.9 to 100.0%) | 41/50 (82.0%; 68.6 to 91.4%) |
| Breast cancer, 8 May 2015, -80 °C | 7 | 0 | 0/7 (0.0%; 0.0 to 41.0%) | 3/7 (42.9%; 9.9 to 81.6%) |
| Benign breast disease, September 2014, -20 °C | 8 | 0 | 8/8 (100.0%; 63.1 to 100.0%) | 8/8 (100.0%; 63.1 to 100.0%) |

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

| Index | Cancers found, -20 °C route | Cancer hospital, cancer-free | Outside controls |
| --- | --- | --- | --- |
| Oesophagus | 555/566 (98.1%; 96.5 to 99.0%) | 155/568 (27.3%; 23.7 to 31.2%) | 79/4541 (1.7%; 1.4 to 2.2%) |
| Liver | 322/348 (92.5%; 89.2 to 95.1%) | 42/568 (7.4%; 5.4 to 9.9%) | 13/4541 (0.3%; 0.2 to 0.5%) |
| Stomach | 1374/1418 (96.9%; 95.9 to 97.7%) | 22/568 (3.9%; 2.4 to 5.8%) | 207/4541 (4.6%; 4.0 to 5.2%) |
| Thirteen cancer types | 9823/9921 (99.0%; 98.8 to 99.2%) | 558/568 (98.2%; 96.8 to 99.2%) | 17/4541 (0.4%; 0.2 to 0.6%) |
| Rebuilt four-microRNA model | 7537/9921 (76.0%; 75.1 to 76.8%) | 22/568 (3.9%; 2.4 to 5.8%) | 25/4541 (0.6%; 0.4 to 0.8%) |
| Rebuilt model for seven cancer types | 7882/9921 (79.4%; 78.6 to 80.2%) | 28/568 (4.9%; 3.3 to 7.0%) | 14/4541 (0.3%; 0.2 to 0.5%) |

### GSE59856 with the value distribution of GSE211692

| Index | Cancers found, -80 °C route | Healthy volunteers called cancer |
| --- | --- | --- |
| Oesophagus | 0/23 (0.0%; 0.0 to 14.8%) | 0/122 (0.0%; 0.0 to 3.0%) |
| Liver | 1/33 (3.0%; 0.1 to 15.8%) | 0/122 (0.0%; 0.0 to 3.0%) |
| Stomach | 0/36 (0.0%; 0.0 to 9.7%) | 84/122 (68.9%; 59.8 to 76.9%) |
| Thirteen cancer types | 3/263 (1.1%; 0.2 to 3.3%) | 0/122 (0.0%; 0.0 to 3.0%) |
| Rebuilt four-microRNA model | 0/263 (0.0%; 0.0 to 1.4%) | 0/122 (0.0%; 0.0 to 3.0%) |
| Rebuilt model for seven cancer types | 0/263 (0.0%; 0.0 to 1.4%) | 0/122 (0.0%; 0.0 to 3.0%) |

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
| Thirteen cancer types | 23/139 (16.5%; 10.8 to 23.8%) | 7/46 (15.2%; 6.3 to 28.9%) | 16/93 (17.2%; 10.2 to 26.4%) |
| Rebuilt four-microRNA model | 87/139 (62.6%; 54.0 to 70.6%) | 40/46 (87.0%; 73.7 to 95.1%) | 47/93 (50.5%; 40.0 to 61.1%) |
| Oesophagus, four pairs | 52/139 (37.4%; 29.4 to 46.0%) | 22/46 (47.8%; 32.9 to 63.1%) | 30/93 (32.3%; 22.9 to 42.7%) |
| Prostate | 3/139 (2.2%; 0.4 to 6.2%) | 1/46 (2.2%; 0.1 to 11.5%) | 2/93 (2.2%; 0.3 to 7.6%) |
| Five pairs, glioma | 72/139 (51.8%; 43.2 to 60.3%) | 29/46 (63.0%; 47.5 to 76.8%) | 43/93 (46.2%; 35.8 to 56.9%) |
| Thirteen pairs, ovary | 78/139 (56.1%; 47.5 to 64.5%) | 34/46 (73.9%; 58.9 to 85.7%) | 44/93 (47.3%; 36.9 to 57.9%) |
| One microRNA, stomach | 25/139 (18.0%; 12.0 to 25.4%) | 15/46 (32.6%; 19.5 to 48.0%) | 10/93 (10.8%; 5.3 to 18.9%) |
| Pancreatic and biliary | 18/139 (12.9%; 7.9 to 19.7%) | 14/46 (30.4%; 17.7 to 45.8%) | 4/93 (4.3%; 1.2 to 10.6%) |
| Rebuilt model for seven cancer types | 77/139 (55.4%; 46.7 to 63.8%) | 33/46 (71.7%; 56.5 to 84.0%) | 44/93 (47.3%; 36.9 to 57.9%) |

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

### Pancreatic and biliary index on cancers of the two storage routes

| Cancer | Own data, -80 °C route | GSE211692, -20 °C route | Gap in points (95% interval) | AUC, own data, against volunteers | AUC, -20 °C route, against benign patients | -20 °C route, value distribution of GSE59856 |
| --- | --- | --- | --- | --- | --- | --- |
| Pancreatic cancer | 89/100 (89.0%; 81.2 to 94.4%) | 173/851 (20.3%; 17.7 to 23.2%) | 68.7 (60.5 to 74.1) | 0.99 (0.98 to 1.00) | 0.73 (0.71 to 0.76) | 62/851 (7.3%; 5.6 to 9.2%) |
| Biliary tract cancer | 78/98 (79.6%; 70.3 to 87.1%) | 74/402 (18.4%; 14.7 to 22.5%) | 61.2 (51.3 to 68.8) | 0.98 (0.96 to 0.99) | 0.76 (0.73 to 0.79) | 29/402 (7.2%; 4.9 to 10.2%) |

### All printed formulas of the pancreatic and biliary study

| Formula | Pancreatic, -80 °C | Biliary, -80 °C | Pancreatic, -20 °C | Biliary, -20 °C | Cancer hospital, cancer-free, -20 °C | Outside controls, -80 °C |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 89/100 (89.0%; 81.2 to 94.4%) | 76/98 (77.6%; 68.0 to 85.4%) | 467/851 (54.9%; 51.5 to 58.3%) | 209/402 (52.0%; 47.0 to 57.0%) | 116/568 (20.4%; 17.2 to 24.0%) | 1455/4541 (32.0%; 30.7 to 33.4%) |
| 2 | 85/100 (85.0%; 76.5 to 91.4%) | 71/98 (72.4%; 62.5 to 81.0%) | 330/851 (38.8%; 35.5 to 42.1%) | 209/402 (52.0%; 47.0 to 57.0%) | 104/568 (18.3%; 15.2 to 21.7%) | 360/4541 (7.9%; 7.2 to 8.8%) |
| 3 | 86/100 (86.0%; 77.6 to 92.1%) | 76/98 (77.6%; 68.0 to 85.4%) | 339/851 (39.8%; 36.5 to 43.2%) | 216/402 (53.7%; 48.7 to 58.7%) | 114/568 (20.1%; 16.9 to 23.6%) | 224/4541 (4.9%; 4.3 to 5.6%) |
| 4 | 89/100 (89.0%; 81.2 to 94.4%) | 78/98 (79.6%; 70.3 to 87.1%) | 173/851 (20.3%; 17.7 to 23.2%) | 74/402 (18.4%; 14.7 to 22.5%) | 37/568 (6.5%; 4.6 to 8.9%) | 32/4541 (0.7%; 0.5 to 1.0%) |
| 5a | 87/100 (87.0%; 78.8 to 92.9%) | 78/98 (79.6%; 70.3 to 87.1%) | 168/851 (19.7%; 17.1 to 22.6%) | 71/402 (17.7%; 14.1 to 21.7%) | 36/568 (6.3%; 4.5 to 8.7%) | 28/4541 (0.6%; 0.4 to 0.9%) |
| 5b | 89/100 (89.0%; 81.2 to 94.4%) | 78/98 (79.6%; 70.3 to 87.1%) | 124/851 (14.6%; 12.3 to 17.1%) | 44/402 (10.9%; 8.1 to 14.4%) | 26/568 (4.6%; 3.0 to 6.6%) | 17/4541 (0.4%; 0.2 to 0.6%) |
| 6a | 89/100 (89.0%; 81.2 to 94.4%) | 78/98 (79.6%; 70.3 to 87.1%) | 122/851 (14.3%; 12.0 to 16.9%) | 45/402 (11.2%; 8.3 to 14.7%) | 26/568 (4.6%; 3.0 to 6.6%) | 17/4541 (0.4%; 0.2 to 0.6%) |
| 6b | 89/100 (89.0%; 81.2 to 94.4%) | 77/98 (78.6%; 69.1 to 86.2%) | 204/851 (24.0%; 21.1 to 27.0%) | 75/402 (18.7%; 15.0 to 22.8%) | 56/568 (9.9%; 7.5 to 12.6%) | 40/4541 (0.9%; 0.6 to 1.2%) |
| 7 | 88/100 (88.0%; 80.0 to 93.6%) | 77/98 (78.6%; 69.1 to 86.2%) | 161/851 (18.9%; 16.3 to 21.7%) | 58/402 (14.4%; 11.1 to 18.2%) | 49/568 (8.6%; 6.5 to 11.2%) | 28/4541 (0.6%; 0.4 to 0.9%) |
| 8 | 88/100 (88.0%; 80.0 to 93.6%) | 77/98 (78.6%; 69.1 to 86.2%) | 166/851 (19.5%; 16.9 to 22.3%) | 61/402 (15.2%; 11.8 to 19.1%) | 49/568 (8.6%; 6.5 to 11.2%) | 28/4541 (0.6%; 0.4 to 0.9%) |
| 9a | 87/100 (87.0%; 78.8 to 92.9%) | 79/98 (80.6%; 71.4 to 87.9%) | 137/851 (16.1%; 13.7 to 18.7%) | 28/402 (7.0%; 4.7 to 9.9%) | 46/568 (8.1%; 6.0 to 10.7%) | 35/4541 (0.8%; 0.5 to 1.1%) |
| 9b | 88/100 (88.0%; 80.0 to 93.6%) | 77/98 (78.6%; 69.1 to 86.2%) | 146/851 (17.2%; 14.7 to 19.9%) | 32/402 (8.0%; 5.5 to 11.1%) | 45/568 (7.9%; 5.8 to 10.5%) | 33/4541 (0.7%; 0.5 to 1.0%) |
| 10 | 87/100 (87.0%; 78.8 to 92.9%) | 79/98 (80.6%; 71.4 to 87.9%) | 123/851 (14.5%; 12.2 to 17.0%) | 25/402 (6.2%; 4.1 to 9.0%) | 36/568 (6.3%; 4.5 to 8.7%) | 32/4541 (0.7%; 0.5 to 1.0%) |

### Pancreatic and biliary index by stage, -20 C route

| Stage | Pancreatic cancer | Biliary tract cancer |
| --- | --- | --- |
| 1 | 9/25 (36.0%; 18.0 to 57.5%) | 12/68 (17.6%; 9.5 to 28.8%) |
| 2 | 29/131 (22.1%; 15.4 to 30.2%) | 8/43 (18.6%; 8.4 to 33.4%) |
| 3 | 45/218 (20.6%; 15.5 to 26.6%) | 17/81 (21.0%; 12.7 to 31.5%) |
| 4 | 76/383 (19.8%; 16.0 to 24.2%) | 20/103 (19.4%; 12.3 to 28.4%) |
| not stated | 14/94 (14.9%; 8.4 to 23.7%) | 17/107 (15.9%; 9.5 to 24.2%) |

### Gap in sensitivity between storage routes

| Model | Gap in points (95% interval) |
| --- | --- |
| Oesophagus | 95.7 (86.9 to 97.6) |
| Liver | 94.3 (85.8 to 96.5) |
| Stomach | 98.9 (91.8 to 99.4) |
| Bladder | 93.7 (89.0 to 95.6) |
| Pancreatic cancer | 68.7 (60.5 to 74.1) |
| Biliary tract cancer | 61.2 (51.3 to 68.8) |
| miRBiT, breast, one hospital | 99.6 (94.6 to 99.8) |
| Prostate* | 91.1 (83.9 to 92.7) |
| Oesophagus, four pairs* | 97.5 (90.2 to 98.5) |
| Stomach, one microRNA* | 99.6 (92.4 to 99.8) |
| Model for 13 cancer types* | 97.6 (96.2 to 98.2) |
| Rebuilt four-microRNA model, all but breast* | 81.1 (79.8 to 82.0) |
| Rebuilt model for seven cancer types, all but breast* | 84.9 (83.7 to 85.7) |
| Breast 2016, one hospital* | -10.5 (-20.2 to -4.4) |

### miRBiT calls where both routes share the haemolysis marker level, GSE73002

| Shared level | Marker, log2 | -20 °C route | -80 °C route |
| --- | --- | --- | --- |
| Full range of both routes | -2.66 to 5.49 | 1192/1197 (99.6%; 99.0 to 99.9%) | 0/74 (0.0%; 0.0 to 4.9%) |
| 5th to 95th percentiles of both routes | 0.90 to 1.62 | 193/194 (99.5%; 97.2 to 100.0%) | 0/4 (0.0%; 0.0 to 60.2%) |

### Cancers found by age and sex

| Group | Oesophagus, -20 °C | Oesophagus, -80 °C | Liver, -20 °C | Liver, -80 °C | Stomach, -20 °C | Stomach, -80 °C | Bladder, -20 °C |
| --- | --- | --- | --- | --- | --- | --- | --- |
| All | 553/566 | 1/49 | 335/348 | 1/52 | 1403/1418 | 0/50 | 377/399 |
| Men | 461/471 | 0/43 | 258/270 | 0/41 | 992/1002 | 0/31 | 270/289 |
| Women | 92/95 | 1/6 | 77/78 | 1/11 | 411/416 | 0/19 | 107/110 |
| Below 60 | 109/111 | 1/9 | 54/59 | unknown | 367/369 | 0/10 | 69/75 |
| 60 to 69 | 244/250 | 0/17 | 126/130 | unknown | 518/525 | 0/16 | 133/140 |
| 70 and older | 200/205 | 0/23 | 155/159 | unknown | 518/524 | 0/24 | 175/184 |
| Men, below 60 | 84/86 | 0/7 | 46/50 | unknown | 244/245 | 0/4 | 51/57 |
| Men, 60 to 69 | 208/212 | 0/16 | 102/106 | unknown | 389/392 | 0/12 | 100/107 |
| Men, 70 and older | 169/173 | 0/20 | 110/114 | unknown | 359/365 | 0/15 | 119/125 |
| Women, below 60 | 25/25 | 1/2 | 8/9 | unknown | 123/124 | 0/6 | 18/18 |
| Women, 60 to 69 | 36/38 | 0/1 | 24/24 | unknown | 129/133 | 0/4 | 33/33 |
| Women, 70 and older | 31/32 | 0/3 | 45/45 | unknown | 159/159 | 0/9 | 56/59 |

### Change of the stomach index between storage routes

| microRNA | Weight | Mean change, log2 | Effect on the index |
| --- | --- | --- | --- |
| miR-4257 | 2.06054 | -2.57 | -5.30 |
| miR-6785-5p | -1.25451 | 0.44 | -0.55 |
| miR-187-5p | 0.834875 | 0.66 | 0.55 |
| miR-5739 | -1.07189 | -0.90 | 0.96 |

### Breast index in GSE211692, called cancer by group

| Group | Called cancer |
| --- | --- |
| Biliary tract cancer | 288/402 (71.6%; 67.0 to 76.0%) |
| Bladder cancer | 199/399 (49.9%; 44.9 to 54.9%) |
| Bone and soft tissue sarcomas | 98/299 (32.8%; 27.5 to 38.4%) |
| Breast cancer | 630/675 (93.3%; 91.2 to 95.1%) |
| Colorectal cancer | 1037/1596 (65.0%; 62.6 to 67.3%) |
| Esophageal squamous cell cancer | 282/566 (49.8%; 45.6 to 54.0%) |
| Gastric cancer | 1043/1418 (73.6%; 71.2 to 75.8%) |
| Hepatocellular cancer | 209/348 (60.1%; 54.7 to 65.2%) |
| Intraparenchymal brain tumors | 99/241 (41.1%; 34.8 to 47.6%) |
| Lung cancer | 1153/1699 (67.9%; 65.6 to 70.1%) |
| Ovarian cancer | 239/400 (59.8%; 54.8 to 64.6%) |
| Pancreatic cancer | 587/851 (69.0%; 65.7 to 72.1%) |
| Prostate cancer | 904/1027 (88.0%; 85.9 to 89.9%) |
| All benign patients | 477/568 (84.0%; 80.7 to 86.9%) |
| Benign, men | 313/359 (87.2%; 83.3 to 90.5%) |
| Benign, women | 164/209 (78.5%; 72.3 to 83.8%) |
| Benign, breast or ovary disease | 53/59 (89.8%; 79.2 to 96.2%) |
| Outside controls | 933/4541 (20.5%; 19.4 to 21.8%) |

### Breast index, breast cancer of the -20 C route against cancer-free groups

| Compared with | AUC | Sensitivity at 95% specificity |
| --- | --- | --- |
| Benign patients, all | 0.57 (0.54 to 0.61) | 5.2% (2.5 to 9.2%) |
| Benign patients, women | 0.61 (0.57 to 0.66) | 3.3% (0.9 to 5.9%) |
| Benign breast or ovary disease | 0.55 (0.46 to 0.64) | 2.5% (0.0 to 4.9%) |
| Outside controls, -80 °C | 0.95 (0.94 to 0.96) | 81.8% (78.7 to 84.9%) |
| GSE73002, release 20: benign breast disease, -20 °C | 0.65 (0.58 to 0.72) | 9.8% (5.3 to 25.1%) |

### The same chips under two array releases

| Model | Equal calls | Called cancer, release 20 | Called cancer, release 21 | Median shift of the index |
| --- | --- | --- | --- | --- |
| Oesophagus | 1366/1376 (99.3%; 98.7 to 99.7%) | 63 | 55 | 0.06 |
| Bladder | 1365/1371 (99.6%; 99.0 to 99.8%) | 9 | 13 | -0.27 |
| Liver | 1366/1375 (99.3%; 98.8 to 99.7%) | 25 | 18 | 0.16 |
| Stomach | 1370/1376 (99.6%; 99.1 to 99.8%) | 56 | 54 | 0.06 |
| Glioma | 1367/1375 (99.4%; 98.9 to 99.7%) | 13 | 5 | 0.31 |
| Ovary | 1335/1374 (97.2%; 96.1 to 98.0%) | 139 | 130 | 0.14 |
| Breast 2016 | 1283/1377 (93.2%; 91.7 to 94.4%) | 777 | 683 | 0.19 |
| Lung 2020 | 1374/1377 (99.8%; 99.4 to 100.0%) | 10 | 13 | -0.16 |
| Pancreatic and biliary | 1375/1377 (99.9%; 99.5 to 100.0%) | 8 | 6 | 0.08 |
| miRBiT | 1375/1377 (99.9%; 99.5 to 100.0%) | 587 | 589 | votes |

### Calls by scan period inside one storage route

| Model and group | Scanned | Called cancer |
| --- | --- | --- |
| miRBiT, cancers | 2015 | 4475/4484 (99.8%; 99.6 to 99.9%) |
| miRBiT, cancers | 2016 | 5043/5057 (99.7%; 99.5 to 99.8%) |
| miRBiT, cancers | 2017 | 306/307 (99.7%; 98.2 to 100.0%) |
| miRBiT, cancers | 2018 | 73/73 (100.0%; 95.1 to 100.0%) |
| miRBiT, benign patients | 2015 | 310/310 (100.0%; 98.8 to 100.0%) |
| miRBiT, benign patients | 2016 | 28/28 (100.0%; 87.7 to 100.0%) |
| miRBiT, benign patients | 2017 | 230/230 (100.0%; 98.4 to 100.0%) |
| miRBiT, outside controls | 2015 | 9/1782 (0.5%; 0.2 to 1.0%) |
| miRBiT, outside controls | 2016 | 7/1941 (0.4%; 0.1 to 0.7%) |
| miRBiT, outside controls | 2017 | 1/818 (0.1%; 0.0 to 0.7%) |
| miRBiT, breast cancers not used for training, GSE73002 | 2014-09 | 10/10 (100.0%; 69.2 to 100.0%) |
| miRBiT, breast cancers not used for training, GSE73002 | 2015-01 | 37/37 (100.0%; 90.5 to 100.0%) |
| miRBiT, breast cancers not used for training, GSE73002 | 2015-02 | 228/230 (99.1%; 96.9 to 99.9%) |
| miRBiT, breast cancers not used for training, GSE73002 | 2015-03 | 253/253 (100.0%; 98.6 to 100.0%) |
| miRBiT, breast cancers not used for training, GSE73002 | 2015-04 | 127/129 (98.4%; 94.5 to 99.8%) |
| Oesophagus index, own cancers | 2015-08 | 82/87 (94.3%; 87.1 to 98.1%) |
| Oesophagus index, own cancers | 2015-09 | 8/12 (66.7%; 34.9 to 90.1%) |
| Oesophagus index, own cancers | 2015-10 | 143/146 (97.9%; 94.1 to 99.6%) |
| Oesophagus index, own cancers | 2015-11 | 319/320 (99.7%; 98.3 to 100.0%) |
| Bladder index, own cancers | 2016-07 | 262/271 (96.7%; 93.8 to 98.5%) |
| Bladder index, own cancers | 2016-08 | 108/110 (98.2%; 93.6 to 99.8%) |
| Bladder index, own cancers | 2016-09 | 7/18 (38.9%; 17.3 to 64.3%) |
| Liver index, own cancers | 2015-07 | 144/150 (96.0%; 91.5 to 98.5%) |
| Liver index, own cancers | 2015-08 | 45/45 (100.0%; 92.1 to 100.0%) |
| Liver index, own cancers | 2016-02 | 146/153 (95.4%; 90.8 to 98.1%) |
| Stomach index, own cancers | 2016-01 | 295/296 (99.7%; 98.1 to 100.0%) |
| Stomach index, own cancers | 2016-02 | 134/134 (100.0%; 97.3 to 100.0%) |
| Stomach index, own cancers | 2016-05 | 574/584 (98.3%; 96.9 to 99.2%) |
| Stomach index, own cancers | 2016-06 | 387/389 (99.5%; 98.2 to 99.9%) |
| Stomach index, own cancers | 2016-07 | 13/15 (86.7%; 59.5 to 98.3%) |

### Every index on six cancer types of both storage routes

| Index | Pancreatic | Biliary | Colorectal | Stomach | Oesophagus | Liver |
| --- | --- | --- | --- | --- | --- | --- |
| Oesophagus | 625/851 (73%) against 18/100 (18%) | 306/402 (76%) against 24/98 (24%) | 899/1596 (56%) against 3/50 (6%) | 757/1418 (53%) against 2/50 (4%) | 553/566 (98%) against 1/49 (2%) | 284/348 (82%) against 3/52 (6%) |
| Bladder | 38/851 (4%) against 2/99 (2%) | 149/402 (37%) against 3/98 (3%) | 160/1596 (10%) against 0/50 (0%) | 422/1418 (30%) against 0/50 (0%) | 21/566 (4%) against 0/49 (0%) | 15/348 (4%) against 0/52 (0%) |
| Liver | 638/851 (75%) against 3/99 (3%) | 368/402 (92%) against 1/98 (1%) | 954/1596 (60%) against 0/50 (0%) | 1235/1418 (87%) against 1/50 (2%) | 421/566 (74%) against 0/50 (0%) | 335/348 (96%) against 1/52 (2%) |
| Stomach | 160/851 (19%) against 36/100 (36%) | 208/402 (52%) against 27/98 (28%) | 670/1596 (42%) against 0/50 (0%) | 1403/1418 (99%) against 0/50 (0%) | 212/566 (37%) against 0/49 (0%) | 161/348 (46%) against 1/52 (2%) |
| Glioma | 27/851 (3%) against 1/100 (1%) | 30/402 (7%) against 0/98 (0%) | 63/1596 (4%) against 1/50 (2%) | 131/1418 (9%) against 1/50 (2%) | 18/566 (3%) against 0/50 (0%) | 18/348 (5%) against 0/52 (0%) |
| Ovary | 628/851 (74%) against 1/100 (1%) | 321/402 (80%) against 1/98 (1%) | 1115/1596 (70%) against 0/50 (0%) | 1139/1418 (80%) against 0/50 (0%) | 530/566 (94%) against 0/50 (0%) | 304/348 (87%) against 0/52 (0%) |
| Breast 2016 | 587/851 (69%) against 32/99 (32%) | 288/402 (72%) against 30/98 (31%) | 1037/1596 (65%) against 29/50 (58%) | 1043/1418 (74%) against 24/50 (48%) | 282/566 (50%) against 35/50 (70%) | 209/348 (60%) against 20/52 (38%) |
| Lung 2020 | 391/851 (46%) against 64/100 (64%) | 304/402 (76%) against 56/98 (57%) | 882/1596 (55%) against 3/50 (6%) | 1364/1418 (96%) against 2/50 (4%) | 424/566 (75%) against 1/50 (2%) | 243/348 (70%) against 4/52 (8%) |
| Pancreatic and biliary | 173/851 (20%) against 89/100 (89%) | 74/402 (18%) against 78/98 (80%) | 309/1596 (19%) against 12/50 (24%) | 370/1418 (26%) against 4/50 (8%) | 233/566 (41%) against 10/50 (20%) | 68/348 (20%) against 5/52 (10%) |

### Ranking inside a storage route and in the reverse test

| Comparison | AUC | Sensitivity at 95% specificity | Comparison group called cancer |
| --- | --- | --- | --- |
| Oesophagus: own cancer against benign patients, -20 °C route | 0.98 (0.98 to 0.99) | 93.8% (91.0 to 97.5%) | 49/568 (8.6%; 6.5 to 11.2%) |
| Liver: own cancer against benign patients, -20 °C route | 0.98 (0.98 to 0.99) | 90.5% (81.6 to 97.4%) | 39/568 (6.9%; 4.9 to 9.3%) |
| Stomach: own cancer against benign patients, -20 °C route | 0.99 (0.99 to 1.00) | 99.0% (97.5 to 99.6%) | 26/568 (4.6%; 3.0 to 6.6%) |
| Bladder: own cancer against benign patients, -20 °C route | 0.99 (0.98 to 0.99) | 96.7% (91.7 to 98.5%) | 24/568 (4.2%; 2.7 to 6.2%) |
| Pancreatic and biliary, pancreatic: own data, healthy volunteers | 0.99 (0.98 to 1.00) | 97.0% (92.0 to 100.0%) | 0/150 (0.0%; 0.0 to 2.4%) |
| Pancreatic and biliary, pancreatic: benign patients, -20 °C | 0.73 (0.71 to 0.76) | 17.7% (11.3 to 22.4%) | 37/568 (6.5%; 4.6 to 8.9%) |
| Pancreatic and biliary, pancreatic: outside controls, -80 °C | 0.87 (0.86 to 0.88) | 51.1% (47.4 to 55.7%) | 32/4541 (0.7%; 0.5 to 1.0%) |
| Pancreatic and biliary, biliary: own data, healthy volunteers | 0.98 (0.96 to 0.99) | 89.8% (81.6 to 94.9%) | 0/150 (0.0%; 0.0 to 2.4%) |
| Pancreatic and biliary, biliary: benign patients, -20 °C | 0.76 (0.73 to 0.79) | 14.9% (7.5 to 19.9%) | 37/568 (6.5%; 4.6 to 8.9%) |
| Pancreatic and biliary, biliary: outside controls, -80 °C | 0.91 (0.89 to 0.92) | 53.7% (48.3 to 60.2%) | 32/4541 (0.7%; 0.5 to 1.0%) |
| Pancreatic and biliary, both own types against four other cancer types, -80 °C route | 0.91 (0.88 to 0.94) | 54.5% (38.4 to 72.2%) | 31/202 (15.3%; 10.7 to 21.1%) |
| Pancreatic and biliary, both own types against four other cancer types, -20 °C route | 0.48 (0.47 to 0.50) | 3.8% (2.8 to 5.1%) | 980/3928 (24.9%; 23.6 to 26.3%) |

### Models of the training experiment on GSE59856

| Training arm | Values | Cut-off | Cancers called | Volunteers called | AUC |
| --- | --- | --- | --- | --- | --- |
| `outside_only` | as deposited | fixed | 203/400 (50.8%; 45.7 to 55.8%) | 91/150 (60.7%; 52.4 to 68.5%) | 0.48 (0.43 to 0.53) |
| `outside_only` | as deposited | learned | 114/400 (28.5%; 24.1 to 33.2%) | 19/150 (12.7%; 7.8 to 19.1%) | 0.48 (0.43 to 0.53) |
| `outside_only` | value distribution of GSE211692 | fixed | 92/400 (23.0%; 19.0 to 27.4%) | 8/150 (5.3%; 2.3 to 10.2%) | 0.47 (0.42 to 0.52) |
| `outside_only` | value distribution of GSE211692 | learned | 35/400 (8.8%; 6.2 to 12.0%) | 0/150 (0.0%; 0.0 to 2.4%) | 0.47 (0.42 to 0.52) |
| `mixed_controls` | as deposited | fixed | 78/400 (19.5%; 15.7 to 23.7%) | 5/150 (3.3%; 1.1 to 7.6%) | 0.47 (0.43 to 0.52) |
| `mixed_controls` | as deposited | learned | 0/400 (0.0%; 0.0 to 0.9%) | 0/150 (0.0%; 0.0 to 2.4%) | 0.47 (0.43 to 0.52) |
| `mixed_controls` | value distribution of GSE211692 | fixed | 145/400 (36.2%; 31.5 to 41.2%) | 49/150 (32.7%; 25.2 to 40.8%) | 0.45 (0.40 to 0.49) |
| `mixed_controls` | value distribution of GSE211692 | learned | 3/400 (0.8%; 0.2 to 2.2%) | 0/150 (0.0%; 0.0 to 2.4%) | 0.45 (0.40 to 0.49) |
| `hospital_only` | as deposited | fixed | 400/400 (100.0%; 99.1 to 100.0%) | 150/150 (100.0%; 97.6 to 100.0%) | 0.31 (0.26 to 0.35) |
| `hospital_only` | as deposited | learned | 166/400 (41.5%; 36.6 to 46.5%) | 110/150 (73.3%; 65.5 to 80.2%) | 0.31 (0.26 to 0.35) |
| `hospital_only` | value distribution of GSE211692 | fixed | 400/400 (100.0%; 99.1 to 100.0%) | 150/150 (100.0%; 97.6 to 100.0%) | 0.34 (0.30 to 0.39) |
| `hospital_only` | value distribution of GSE211692 | learned | 263/400 (65.8%; 60.9 to 70.4%) | 133/150 (88.7%; 82.5 to 93.3%) | 0.34 (0.30 to 0.39) |

### Cancers found where both routes share the haemolysis marker level

| Index | Median marker, -20 °C / -80 °C | Shared level | -20 °C route | -80 °C route | Gap in points (95% interval) |
| --- | --- | --- | --- | --- | --- |
| Oesophagus | 1.95 / 2.49 | 0.43 to 5.31 | 411/421 (97.6%; 95.7 to 98.9%) | 1/43 (2.3%; 0.1 to 12.3%) | 95.3 (85.4 to 97.5) |
| Stomach | 1.89 / 3.06 | 0.69 to 3.74 | 1260/1274 (98.9%; 98.2 to 99.4%) | 0/34 (0.0%; 0.0 to 10.3%) | 98.9 (88.7 to 99.3) |
| Liver | 1.81 / 2.26 | 0.00 to 4.93 | 268/281 (95.4%; 92.2 to 97.5%) | 1/48 (2.1%; 0.1 to 11.1%) | 93.3 (83.9 to 95.9) |
| Pancreatic (reverse test) | 1.65 / 1.80 | -0.34 to 4.10 | 129/612 (21.1%; 17.9 to 24.5%) | 81/90 (90.0%; 81.9 to 95.3%) | 68.9 (60.3 to 74.5) |
| Biliary (reverse test) | 1.92 / 1.72 | -0.39 to 4.35 | 60/326 (18.4%; 14.3 to 23.0%) | 68/84 (81.0%; 70.9 to 88.7%) | 62.5 (51.8 to 70.5) |
| miRBiT | 1.82 / 2.18 | -0.21 to 4.64 | 8265/8286 (99.7%; 99.6 to 99.8%) | 11/358 (3.1%; 1.5 to 5.4%) | 96.7 (94.3 to 98.0) |
| Thirteen cancer types | 1.72 / 2.18 | -0.21 to 4.64 | 5441/5519 (98.6%; 98.2 to 98.9%) | 3/360 (0.8%; 0.2 to 2.4%) | 97.8 (96.1 to 98.4) |
| Rebuilt four-microRNA model | 1.94 / 2.18 | -0.21 to 4.64 | 5386/6344 (84.9%; 84.0 to 85.8%) | 0/358 (0.0%; 0.0 to 1.0%) | 84.9 (83.5 to 85.8) |
| Oesophagus, four pairs | 1.95 / 2.49 | 0.43 to 5.31 | 412/421 (97.9%; 96.0 to 99.0%) | 0/44 (0.0%; 0.0 to 8.0%) | 97.9 (89.6 to 98.9) |
| One microRNA, stomach | 1.89 / 3.06 | 0.69 to 3.74 | 1269/1274 (99.6%; 99.1 to 99.9%) | 0/34 (0.0%; 0.0 to 10.3%) | 99.6 (89.4 to 99.8) |
| Prostate | 2.22 / 3.40 | 2.44 to 6.51 | 344/365 (94.2%; 91.3 to 96.4%) | 0/83 (0.0%; 0.0 to 4.3%) | 94.2 (89.0 to 96.2) |

### Side models and controls of the training experiment

| Variant | Balanced accuracy, prostate | Balanced accuracy, bone and soft tissue | Balanced accuracy, breast and ovary | AUC, prostate | AUC, bone and soft tissue | AUC, breast and ovary |
| --- | --- | --- | --- | --- | --- | --- |
| Attempt 1 | 0.60 / 0.50 / 0.69 | 0.51 / 0.50 / 0.54 | 0.51 / 0.50 / 0.52 | 0.88 / 0.61 / 0.90 | 0.82 / 0.64 / 0.81 | 0.78 / 0.54 / 0.80 |
| Attempt 2, learned cut-off | 0.79 / 0.50 / 0.82 | 0.74 / 0.50 / 0.73 | 0.71 / 0.50 / 0.73 | 0.88 / 0.61 / 0.90 | 0.82 / 0.64 / 0.81 | 0.78 / 0.54 / 0.80 |
| Gradient boosting | 0.69 / 0.50 / 0.87 | 0.51 / 0.50 / 0.52 | 0.51 / 0.50 / 0.52 | 0.95 / 0.47 / 0.96 | 0.91 / 0.57 / 0.88 | 0.71 / 0.48 / 0.72 |
| Random forest | 0.49 / 0.50 / 0.49 | 0.50 / 0.50 / 0.51 | 0.50 / 0.50 / 0.54 | 0.81 / 0.53 / 0.85 | 0.90 / 0.70 / 0.88 | 0.77 / 0.54 / 0.82 |
| Group-robust logistic regression | 0.70 / 0.50 / 0.79 | 0.56 / 0.50 / 0.61 | 0.52 / 0.50 / 0.60 | 0.88 / 0.62 / 0.90 | 0.79 / 0.59 / 0.83 | 0.73 / 0.53 / 0.77 |
| Correlation alignment | 0.61 / none / none | 0.51 / none / none | 0.51 / none / none | 0.89 / none / none | 0.81 / none / none | 0.78 / none / none |
| 211 most expressed microRNAs | 0.73 / 0.50 / 0.78 | 0.55 / 0.50 / 0.57 | 0.50 / 0.50 / 0.50 | 0.91 / 0.72 / 0.91 | 0.78 / 0.67 / 0.78 | 0.69 / 0.56 / 0.69 |
| Ranks within a sample | 0.59 / 0.50 / 0.66 | 0.52 / 0.50 / 0.54 | 0.51 / 0.50 / 0.54 | 0.87 / 0.71 / 0.88 | 0.82 / 0.69 / 0.79 | 0.77 / 0.55 / 0.80 |
| Quantile normalised | 0.61 / 0.50 / 0.68 | 0.52 / 0.50 / 0.53 | 0.51 / 0.50 / 0.53 | 0.88 / 0.69 / 0.90 | 0.81 / 0.66 / 0.79 | 0.77 / 0.55 / 0.79 |
| 211 microRNAs, ranks | 0.70 / 0.50 / 0.79 | 0.56 / 0.50 / 0.59 | 0.50 / 0.50 / 0.49 | 0.90 / 0.70 / 0.93 | 0.81 / 0.64 / 0.81 | 0.67 / 0.55 / 0.67 |
| Control: age and sex only | 0.33 / 0.31 / 0.40 | 0.45 / 0.55 / 0.45 | 0.71 / 0.78 / 0.52 | 0.32 / 0.30 / 0.37 | 0.42 / 0.46 / 0.57 | 0.77 / 0.73 / 0.53 |
| Control: shuffled labels | 0.51 / 0.49 / 0.51 | 0.52 / 0.52 / 0.52 | 0.50 / 0.51 / 0.50 | 0.53 / 0.50 / 0.52 | 0.51 / 0.51 / 0.51 | 0.51 / 0.52 / 0.52 |
| Hospital controls 10% of the controls | 0.50 | 0.50 | 0.50 | 0.80 | 0.77 | 0.72 |
| Hospital controls 25% of the controls | 0.52 | 0.50 | 0.50 | 0.86 | 0.80 | 0.76 |
| Hospital controls 75% of the controls | 0.66 | 0.53 | 0.51 | 0.89 | 0.82 | 0.79 |
| Best possible cut-off, uses test labels | 0.83 / 0.61 / 0.85 | 0.76 / 0.62 / 0.75 | 0.74 / 0.57 / 0.76 | not applicable | not applicable | not applicable |

### Own cancers found by stage, -20 C route

| Stage | Oesophagus | Liver | Stomach | Bladder |
| --- | --- | --- | --- | --- |
| 0 | none | none | none | 73/75 (97%) |
| 1 | 241/247 (98%) | 151/154 (98%) | 1323/1337 (99%) | 118/126 (94%) |
| 2 | 113/115 (98%) | 73/76 (96%) | 16/16 (100%) | 19/20 (95%) |
| 3 | 122/124 (98%) | 78/82 (95%) | 6/6 (100%) | 2/2 (100%) |
| 4 | 15/15 (100%) | 16/19 (84%) | none | 15/15 (100%) |
| not stated | 62/65 (95%) | 17/17 (100%) | 58/59 (98%) | 150/161 (93%) |

### Range of calls between scan months, without the samples that built the index

| Model | Groups | Difference above 20 points | Above 50 points | Group of largest difference | Lowest month | Highest month |
| --- | --- | --- | --- | --- | --- | --- |
| Oesophagus | 14 | 11 | 5 | Bone and soft tissue sarcomas, -20 °C | 2015-05: 6/54 (11%) | 2016-01: 235/236 (100%) |
| Bladder | 14 | 7 | 3 | Biliary tract cancer, -20 °C | 2015-08: 9/212 (4%) | 2016-07: 58/61 (95%) |
| Liver | 14 | 8 | 4 | Bone and soft tissue sarcomas, -20 °C | 2015-05: 1/51 (2%) | 2016-01: 195/214 (91%) |
| Stomach | 14 | 9 | 5 | Colorectal cancer, -20 °C | 2015-05: 7/335 (2%) | 2016-02: 122/122 (100%) |
| Glioma | 14 | 4 | 1 | Breast cancer, -20 °C | 2015-04: 2/410 (0%) | 2018-01: 49/56 (88%) |
| Ovary | 14 | 8 | 2 | Bone and soft tissue sarcomas, -20 °C | 2015-05: 13/33 (39%) | 2016-01: 138/149 (93%) |
| Breast 2016 | 15 | 11 | 4 | Bone and soft tissue sarcomas, -20 °C | 2016-01: 37/236 (16%) | 2015-05: 52/54 (96%) |
| Lung 2020 | 15 | 8 | 4 | Bone and soft tissue sarcomas, -20 °C | 2015-05: 0/54 (0%) | 2016-01: 225/236 (95%) |
| Pancreatic and biliary | 15 | 10 | 2 | Lung cancer, -20 °C | 2016-05: 11/69 (16%) | 2015-11: 101/109 (93%) |
| miRBiT | 15 | 0 | 0 | Ovarian cancer, -20 °C | 2016-12: 143/153 (93%) | 2015-09: 45/45 (100%) |
| Prostate | 15 | 8 | 2 | Breast cancer, -20 °C | 2018-01: 0/56 (0%) | 2015-04: 240/410 (59%) |
| Five pairs, glioma | 14 | 1 | 0 | Benign patients, -20 °C | 2015-04: 14/20 (70%) | 2017-10: 136/136 (100%) |
| Thirteen pairs, ovary | 14 | 3 | 2 | Bone and soft tissue sarcomas, -20 °C | 2015-05: 3/33 (9%) | 2016-01: 146/149 (98%) |
| One microRNA, stomach | 14 | 8 | 5 | Colorectal cancer, -20 °C | 2015-05: 9/337 (3%) | 2016-02: 122/122 (100%) |
| Four pairs, oesophagus | 14 | 6 | 5 | Bone and soft tissue sarcomas, -20 °C | 2015-05: 0/54 (0%) | 2016-01: 226/236 (96%) |
| Thirteen cancer types | 12 | 0 | 0 | Bone and soft tissue sarcomas, -20 °C | 2015-05: 18/23 (78%) | 2016-01: 94/98 (96%) |
| Four microRNAs, rebuilt | 15 | 5 | 4 | Benign patients, -20 °C | 2015-03: 0/121 (0%) | 2016-12: 27/28 (96%) |
| Seven cancer types, rebuilt | 15 | 6 | 4 | Benign patients, -20 °C | 2015-03: 0/102 (0%) | 2016-12: 25/26 (96%) |

### Calls by scan month in the groups of largest difference

| Model | Group | Scanned | Called cancer |
| --- | --- | --- | --- |
| Oesophagus | Bone and soft tissue sarcomas, -20 °C | 2015-05 | 6/54 (11.1%; 4.2 to 22.6%) |
| Oesophagus | Bone and soft tissue sarcomas, -20 °C | 2016-01 | 235/236 (99.6%; 97.7 to 100.0%) |
| Oesophagus | Prostate cancer, -20 °C | 2016-08 | 115/131 (87.8%; 80.9 to 92.9%) |
| Oesophagus | Prostate cancer, -20 °C | 2016-09 | 159/484 (32.9%; 28.7 to 37.2%) |
| Oesophagus | Prostate cancer, -20 °C | 2016-10 | 81/400 (20.2%; 16.4 to 24.5%) |
| Bladder | Biliary tract cancer, -20 °C | 2015-08 | 9/212 (4.2%; 2.0 to 7.9%) |
| Bladder | Biliary tract cancer, -20 °C | 2016-06 | 63/69 (91.3%; 82.0 to 96.7%) |
| Bladder | Biliary tract cancer, -20 °C | 2016-07 | 58/61 (95.1%; 86.3 to 99.0%) |
| Bladder | Prostate cancer, -20 °C | 2016-08 | 128/131 (97.7%; 93.5 to 99.5%) |
| Bladder | Prostate cancer, -20 °C | 2016-09 | 93/462 (20.1%; 16.6 to 24.1%) |
| Bladder | Prostate cancer, -20 °C | 2016-10 | 34/383 (8.9%; 6.2 to 12.2%) |
| Liver | Bone and soft tissue sarcomas, -20 °C | 2015-05 | 1/51 (2.0%; 0.0 to 10.4%) |
| Liver | Bone and soft tissue sarcomas, -20 °C | 2016-01 | 195/214 (91.1%; 86.5 to 94.6%) |
| Liver | Prostate cancer, -20 °C | 2016-08 | 121/131 (92.4%; 86.4 to 96.3%) |
| Liver | Prostate cancer, -20 °C | 2016-09 | 160/471 (34.0%; 29.7 to 38.4%) |
| Liver | Prostate cancer, -20 °C | 2016-10 | 54/388 (13.9%; 10.6 to 17.8%) |
| Stomach | Colorectal cancer, -20 °C | 2015-04 | 17/353 (4.8%; 2.8 to 7.6%) |
| Stomach | Colorectal cancer, -20 °C | 2015-05 | 7/335 (2.1%; 0.8 to 4.3%) |
| Stomach | Colorectal cancer, -20 °C | 2015-09 | 144/329 (43.8%; 38.3 to 49.3%) |
| Stomach | Colorectal cancer, -20 °C | 2015-10 | 17/46 (37.0%; 23.2 to 52.5%) |
| Stomach | Colorectal cancer, -20 °C | 2016-02 | 122/122 (100.0%; 97.0 to 100.0%) |
| Stomach | Colorectal cancer, -20 °C | 2016-03 | 334/342 (97.7%; 95.4 to 99.0%) |
| Stomach | Hepatocellular cancer, -20 °C | 2015-07 | 7/150 (4.7%; 1.9 to 9.4%) |
| Stomach | Hepatocellular cancer, -20 °C | 2015-08 | 5/45 (11.1%; 3.7 to 24.1%) |
| Stomach | Hepatocellular cancer, -20 °C | 2016-02 | 149/153 (97.4%; 93.4 to 99.3%) |
| miRBiT | Ovarian cancer, -20 °C | 2015-09 | 45/45 (100.0%; 92.1 to 100.0%) |
| miRBiT | Ovarian cancer, -20 °C | 2015-10 | 202/202 (100.0%; 98.2 to 100.0%) |
| miRBiT | Ovarian cancer, -20 °C | 2016-12 | 143/153 (93.5%; 88.3 to 96.8%) |
| Pancreatic and biliary | Pancreatic cancer, -20 °C | 2015-06 | 73/362 (20.2%; 16.2 to 24.7%) |
| Pancreatic and biliary | Pancreatic cancer, -20 °C | 2015-07 | 45/262 (17.2%; 12.8 to 22.3%) |
| Pancreatic and biliary | Pancreatic cancer, -20 °C | 2015-08 | 54/226 (23.9%; 18.5 to 30.0%) |
| Pancreatic and biliary | Biliary tract cancer, -20 °C | 2015-08 | 39/230 (17.0%; 12.3 to 22.4%) |
| Pancreatic and biliary | Biliary tract cancer, -20 °C | 2016-06 | 6/78 (7.7%; 2.9 to 16.0%) |
| Pancreatic and biliary | Biliary tract cancer, -20 °C | 2016-07 | 20/69 (29.0%; 18.7 to 41.2%) |

### Own cancers against other samples of the same scan month

| Index | Month and comparison group | AUC | Own cancers called | Others called |
| --- | --- | --- | --- | --- |
| Oesophagus | 2015-08, other cancers | 0.42 (0.36 to 0.48) | 82/87 (94%) | 467/501 (93%) |
| Oesophagus | 2015-10, other cancers | 0.64 (0.59 to 0.70) | 143/146 (98%) | 230/249 (92%) |
| Oesophagus | 2015-11, other cancers | 0.75 (0.68 to 0.81) | 319/320 (100%) | 80/110 (73%) |
| Bladder | 2016-07, other cancers | 0.53 (0.45 to 0.60) | 262/271 (97%) | 78/84 (93%) |
| Bladder | 2016-08, other cancers | 0.45 (0.38 to 0.52) | 108/110 (98%) | 128/131 (98%) |
| Liver | 2015-07, other cancers | 0.69 (0.63 to 0.74) | 144/150 (96%) | 229/262 (87%) |
| Liver | 2015-07, outside controls | 1.00 (1.00 to 1.00) | 144/150 (96%) | 3/461 (1%) |
| Liver | 2015-08, other cancers | 0.80 (0.74 to 0.86) | 45/45 (100%) | 469/543 (86%) |
| Liver | 2016-02, other cancers | 0.53 (0.47 to 0.58) | 146/153 (95%) | 280/305 (92%) |
| Stomach | 2016-01, other cancers | 0.85 (0.81 to 0.88) | 295/296 (100%) | 139/249 (56%) |
| Stomach | 2016-01, outside controls | 0.85 (0.81 to 0.88) | 295/296 (100%) | 155/190 (82%) |
| Stomach | 2016-02, other cancers | 0.47 (0.42 to 0.53) | 134/134 (100%) | 320/324 (99%) |
| Stomach | 2016-05, other cancers | 0.52 (0.44 to 0.61) | 574/584 (98%) | 64/69 (93%) |
| Stomach | 2016-06, other cancers | 0.56 (0.49 to 0.62) | 387/389 (99%) | 78/78 (100%) |
| Ovary | 2015-09, other cancers | 0.68 (0.60 to 0.75) | 43/45 (96%) | 303/351 (86%) |
| Ovary | 2015-09, outside controls | 1.00 (1.00 to 1.00) | 43/45 (96%) | 0/109 (0%) |
| Ovary | 2015-10, other cancers | 0.47 (0.41 to 0.52) | 198/202 (98%) | 186/193 (96%) |
| Ovary | 2016-12, outside controls | 1.00 (1.00 to 1.00) | 153/153 (100%) | 1/581 (0%) |
| Breast 2016 | 2015-04, other cancers | 0.69 (0.66 to 0.73) | 392/410 (96%) | 297/368 (81%) |
| Breast 2016 | 2015-04, outside controls | 0.97 (0.96 to 0.98) | 392/410 (96%) | 6/62 (10%) |
| Breast 2016 | 2015-05, other cancers | 0.64 (0.59 to 0.69) | 171/192 (89%) | 303/391 (77%) |
| Breast 2016 | 2015-05, outside controls | 0.92 (0.88 to 0.95) | 171/192 (89%) | 50/158 (32%) |
| Lung 2020 | 2015-11, other cancers | 0.88 (0.84 to 0.91) | 108/109 (99%) | 239/321 (74%) |
| Lung 2020 | 2016-02, other cancers | 0.60 (0.48 to 0.72) | 20/20 (100%) | 430/438 (98%) |
| Lung 2020 | 2016-03, other cancers | 0.46 (0.42 to 0.50) | 465/477 (97%) | 332/360 (92%) |
| Lung 2020 | 2016-05, other cancers | 0.28 (0.22 to 0.35) | 55/69 (80%) | 550/584 (94%) |
| Lung 2020 | 2017-04, other cancers | 1.00 (1.00 to 1.00) | 64/64 (100%) | 3/40 (8%) |
| Glioma | 2017-04, other cancers | 0.95 (0.89 to 0.99) | 36/40 (90%) | 6/64 (9%) |

### All models on breast cancers of one hospital by storage route

| Model | Period | -20 °C route | -80 °C route | Median index, -20 °C / -80 °C | AUC of route |
| --- | --- | --- | --- | --- | --- |
| Oesophagus | all | 89/1206 (7.4%; 6.0 to 9.0%) | 0/74 (0.0%; 0.0 to 4.9%) | -0.93 / -2.49 | 0.94 |
| Oesophagus | May 2015 | 28/175 (16.0%; 10.9 to 22.3%) | 0/55 (0.0%; 0.0 to 6.5%) | -0.68 / -2.31 | 0.97 |
| Bladder | all | 43/1203 (3.6%; 2.6 to 4.8%) | 0/74 (0.0%; 0.0 to 4.9%) | -2.54 / -3.35 | 0.77 |
| Bladder | May 2015 | 3/174 (1.7%; 0.4 to 5.0%) | 0/55 (0.0%; 0.0 to 6.5%) | -2.70 / -3.32 | 0.75 |
| Liver | all | 228/1205 (18.9%; 16.7 to 21.2%) | 0/74 (0.0%; 0.0 to 4.9%) | -0.84 / -2.87 | 0.96 |
| Liver | May 2015 | 6/175 (3.4%; 1.3 to 7.3%) | 0/55 (0.0%; 0.0 to 6.5%) | -1.46 / -2.86 | 0.91 |
| Stomach | all | 59/1204 (4.9%; 3.8 to 6.3%) | 8/74 (10.8%; 4.8 to 20.2%) | -1.66 / -2.98 | 0.72 |
| Stomach | May 2015 | 6/175 (3.4%; 1.3 to 7.3%) | 0/55 (0.0%; 0.0 to 6.5%) | -1.67 / -3.24 | 0.90 |
| Glioma | all | 55/1205 (4.6%; 3.5 to 5.9%) | 0/74 (0.0%; 0.0 to 4.9%) | -1.43 / -2.37 | 0.79 |
| Glioma | May 2015 | 1/175 (0.6%; 0.0 to 3.1%) | 0/55 (0.0%; 0.0 to 6.5%) | -1.42 / -2.14 | 0.80 |
| Ovary | all | 326/1203 (27.1%; 24.6 to 29.7%) | 0/74 (0.0%; 0.0 to 4.9%) | -0.51 / -2.65 | 0.98 |
| Ovary | May 2015 | 53/175 (30.3%; 23.6 to 37.7%) | 0/55 (0.0%; 0.0 to 6.5%) | -0.45 / -2.54 | 0.99 |
| Breast 2016 | all | 1169/1205 (97.0%; 95.9 to 97.9%) | 64/74 (86.5%; 76.5 to 93.3%) | 2.68 / 0.65 | 0.89 |
| Breast 2016 | May 2015 | 162/175 (92.6%; 87.6 to 96.0%) | 45/55 (81.8%; 69.1 to 90.9%) | 2.21 / 0.46 | 0.86 |
| Lung 2020 | all | 34/1206 (2.8%; 2.0 to 3.9%) | 0/74 (0.0%; 0.0 to 4.9%) | -1.79 / -3.25 | 0.77 |
| Lung 2020 | May 2015 | 1/175 (0.6%; 0.0 to 3.1%) | 0/55 (0.0%; 0.0 to 6.5%) | -2.12 / -3.67 | 0.92 |
| Pancreatic and biliary | all | 3/1206 (0.2%; 0.1 to 0.7%) | 0/74 (0.0%; 0.0 to 4.9%) | -2.54 / -1.72 | 0.19 |
| Pancreatic and biliary | May 2015 | 0/175 (0.0%; 0.0 to 2.1%) | 0/55 (0.0%; 0.0 to 6.5%) | -2.68 / -1.83 | 0.15 |
| miRBiT | all | 1200/1205 (99.6%; 99.0 to 99.9%) | 0/74 (0.0%; 0.0 to 4.9%) | votes | 1.00 |
| miRBiT | May 2015 | 175/175 (100.0%; 97.9 to 100.0%) | 0/55 (0.0%; 0.0 to 6.5%) | votes | 1.00 |

### Calls before and after lung cancer surgery

| Model | Before surgery called cancer | After surgery called cancer | Median index, before / after |
| --- | --- | --- | --- |
| Oesophagus | 1090/1566 (69.6%; 67.3 to 71.9%) | 0/180 (0.0%; 0.0 to 2.0%) | 0.38 / -4.64 |
| Bladder | 223/1566 (14.2%; 12.5 to 16.1%) | 0/180 (0.0%; 0.0 to 2.0%) | -1.02 / -3.57 |
| Liver | 1364/1566 (87.1%; 85.3 to 88.7%) | 0/180 (0.0%; 0.0 to 2.0%) | 1.00 / -3.55 |
| Stomach | 1510/1566 (96.4%; 95.4 to 97.3%) | 0/180 (0.0%; 0.0 to 2.0%) | 1.55 / -3.67 |
| Glioma | 115/1566 (7.3%; 6.1 to 8.7%) | 59/180 (32.8%; 26.0 to 40.2%) | -1.09 / -0.45 |
| Ovary | 1393/1566 (89.0%; 87.3 to 90.5%) | 5/180 (2.8%; 0.9 to 6.4%) | 1.18 / -7.01 |
| Breast 2016 | 1063/1566 (67.9%; 65.5 to 70.2%) | 137/180 (76.1%; 69.2 to 82.1%) | 0.65 / 1.24 |
| Lung 2020 | 1496/1566 (95.5%; 94.4 to 96.5%) | 0/180 (0.0%; 0.0 to 2.0%) | 1.48 / -4.30 |
| Pancreatic and biliary | 599/1566 (38.3%; 35.8 to 40.7%) | 1/180 (0.6%; 0.0 to 3.1%) | -0.31 / -4.04 |
| miRBiT | 1565/1566 (99.9%; 99.6 to 100.0%) | 180/180 (100.0%; 98.0 to 100.0%) | votes |
| Thirteen cancer types | 1559/1566 (99.6%; 99.1 to 99.8%) | 180/180 (100.0%; 98.0 to 100.0%) | 3.88 / 1.94 |
| Rebuilt four-microRNA model | 1552/1566 (99.1%; 98.5 to 99.5%) | 0/180 (0.0%; 0.0 to 2.0%) | 1.99 / -4.12 |
| Oesophagus, four pairs | 1534/1566 (98.0%; 97.1 to 98.6%) | 0/180 (0.0%; 0.0 to 2.0%) | 4.95 / -8.31 |
| Prostate | 1233/1566 (78.7%; 76.6 to 80.7%) | 0/180 (0.0%; 0.0 to 2.0%) | 0.68 / -7.01 |
| Five pairs, glioma | 1502/1566 (95.9%; 94.8 to 96.8%) | 169/180 (93.9%; 89.3 to 96.9%) | 1.00 / 1.00 |
| Thirteen pairs, ovary | 1509/1566 (96.4%; 95.3 to 97.2%) | 0/180 (0.0%; 0.0 to 2.0%) | 1.00 / -1.00 |
| One microRNA, stomach | 1527/1566 (97.5%; 96.6 to 98.2%) | 180/180 (100.0%; 98.0 to 100.0%) | 1.00 / 1.00 |
| Rebuilt model for seven cancer types | 1547/1566 (98.8%; 98.1 to 99.3%) | 0/180 (0.0%; 0.0 to 2.0%) | 1.82 / -2.04 |

### Every model on GSE201359

| Model | Urothelial cancers | Healthy volunteers | Patients with diabetes |
| --- | --- | --- | --- |
| Oesophagus | 0/127 (0.0%; 0.0 to 2.9%) [1] | 0/30 (0.0%; 0.0 to 11.6%) [0] | 0/20 (0.0%; 0.0 to 16.8%) [0] |
| Bladder | 1/120 (0.8%; 0.0 to 4.6%) [8] | 0/30 (0.0%; 0.0 to 11.6%) [0] | 0/19 (0.0%; 0.0 to 17.6%) [1] |
| Liver | 0/69 (0.0%; 0.0 to 5.2%) [59] | 0/29 (0.0%; 0.0 to 11.9%) [1] | 0/20 (0.0%; 0.0 to 16.8%) [0] |
| Stomach | 0/128 (0.0%; 0.0 to 2.8%) [0] | 0/30 (0.0%; 0.0 to 11.6%) [0] | 0/20 (0.0%; 0.0 to 16.8%) [0] |
| Glioma | 75/128 (58.6%; 49.6 to 67.2%) [0] | 1/30 (3.3%; 0.1 to 17.2%) [0] | 13/20 (65.0%; 40.8 to 84.6%) [0] |
| Ovary | 0/119 (0.0%; 0.0 to 3.1%) [9] | 0/30 (0.0%; 0.0 to 11.6%) [0] | 0/20 (0.0%; 0.0 to 16.8%) [0] |
| Breast 2016 | 99/105 (94.3%; 88.0 to 97.9%) [23] | 30/30 (100.0%; 88.4 to 100.0%) [0] | 20/20 (100.0%; 83.2 to 100.0%) [0] |
| Lung 2020 | 6/128 (4.7%; 1.7 to 9.9%) [0] | 0/30 (0.0%; 0.0 to 11.6%) [0] | 0/20 (0.0%; 0.0 to 16.8%) [0] |
| Pancreatic and biliary | 2/123 (1.6%; 0.2 to 5.8%) [5] | 0/30 (0.0%; 0.0 to 11.6%) [0] | 3/20 (15.0%; 3.2 to 37.9%) [0] |
| miRBiT | 0/128 (0.0%; 0.0 to 2.8%) [0] | 0/30 (0.0%; 0.0 to 11.6%) [0] | 0/20 (0.0%; 0.0 to 16.8%) [0] |

### Bladder index by scan month

| Group | Scanned | Called cancer |
| --- | --- | --- |
| Urothelial cancer, GSE201359, -80 °C | 2017-04 | 0/16 (0.0%; 0.0 to 20.6%) |
| Urothelial cancer, GSE201359, -80 °C | 2017-07 | 1/14 (7.1%; 0.2 to 33.9%) |
| Urothelial cancer, GSE201359, -80 °C | 2017-08 | 0/17 (0.0%; 0.0 to 19.5%) |
| Urothelial cancer, GSE201359, -80 °C | 2017-10 | 0/1 (0.0%; 0.0 to 97.5%) |
| Urothelial cancer, GSE201359, -80 °C | 2018-01 | 0/34 (0.0%; 0.0 to 10.3%) |
| Urothelial cancer, GSE201359, -80 °C | 2018-02 | 0/1 (0.0%; 0.0 to 97.5%) |
| Urothelial cancer, GSE201359, -80 °C | 2018-04 | 0/16 (0.0%; 0.0 to 20.6%) |
| Urothelial cancer, GSE201359, -80 °C | 2018-07 | 0/1 (0.0%; 0.0 to 97.5%) |
| Urothelial cancer, GSE201359, -80 °C | 2018-11 | 0/20 (0.0%; 0.0 to 16.8%) |
| Breast cancer, GSE211692, -20 °C | 2018-01 | 0/56 (0.0%; 0.0 to 6.4%) |
| Intraparenchymal brain tumors, GSE211692, -20 °C | 2017-04 | 0/40 (0.0%; 0.0 to 8.8%) |
| Intraparenchymal brain tumors, GSE211692, -20 °C | 2017-05 | 10/201 (5.0%; 2.4 to 9.0%) |
| Lung cancer, GSE211692, -20 °C | 2017-04 | 2/64 (3.1%; 0.4 to 10.8%) |

### Test of the audit procedure with planted answers

| Model | Planted | Pass limit | Result | Verdict |
| --- | --- | --- | --- | --- |
| Oesophagus | No difference | marked in at most 5% of draws; Fisher test below 0.05 in at most 7% | 0.0%; 2.1% | pass |
| Oesophagus | Known shift, 0 to 2 log2 units | found equals expected at all five shifts | 553 of 553, 357 of 357, 52 of 52, 1 of 1, 0 of 0 | pass |
| Oesophagus | Known sensitivity of 5, 20, 50, 90% | marked in at least 95% of draws at 5 and 20%, at most 5% at 50 and 90% | 100.0%, 99.7%, 2.1%, 0.0% | pass |
| Oesophagus | Values moved between datasets | same count in the other dataset, both directions | 49/50 and 1/49 | pass |
| Liver | No difference | marked in at most 5% of draws; Fisher test below 0.05 in at most 7% | 0.0%; 2.9% | pass |
| Liver | Known shift, 0 to 2 log2 units | found equals expected at all five shifts | 335 of 335, 116 of 116, 4 of 4, 0 of 0, 0 of 0 | pass |
| Liver | Known sensitivity of 5, 20, 50, 90% | marked in at least 95% of draws at 5 and 20%, at most 5% at 50 and 90% | 100.0%, 99.5%, 1.6%, 0.0% | pass |
| Liver | Values moved between datasets | same count in the other dataset, both directions | 49/52 and 1/52 | pass |
| Stomach | No difference | marked in at most 5% of draws; Fisher test below 0.05 in at most 7% | 0.0%; 1.4% | pass |
| Stomach | Known shift, 0 to 2 log2 units | found equals expected at all five shifts | 1403 of 1403, 1062 of 1062, 197 of 197, 0 of 0, 0 of 0 | pass |
| Stomach | Known sensitivity of 5, 20, 50, 90% | marked in at least 95% of draws at 5 and 20%, at most 5% at 50 and 90% | 100.0%, 99.4%, 1.7%, 0.0% | pass |
| Stomach | Values moved between datasets | same count in the other dataset, both directions | 49/50 and 0/50 | pass |
| Bladder | No difference | marked in at most 5% of draws; Fisher test below 0.05 in at most 7% | 0.0%; 3.4% | pass |
| Bladder | Known shift, 0 to 2 log2 units | found equals expected at all five shifts | 377 of 377, 80 of 80, 2 of 2, 0 of 0, 0 of 0 | pass |
| Bladder | Known sensitivity of 5, 20, 50, 90% | marked in at least 95% of draws at 5 and 20%, at most 5% at 50 and 90% | 100.0%, 100.0%, 1.8%, 0.0% | pass |
| Bladder | Values moved between datasets | same count in the other dataset, both directions | 122/128 and 1/120 | pass |
| miRBiT | Constant added; pairs reversed | no call changes; no sample called cancer | 0; 0 | pass |

### Both storage routes in the same scan months

| Model | Group of the -20 °C route | Called, -20 °C route | Outside controls called, -80 °C route | Outside controls, range over months | AUC of route, range (months) | AUC without the own series |
| --- | --- | --- | --- | --- | --- | --- |
| Oesophagus | Benign patients | 30/338 (9%) | 4/1483 (0%) | 0 to 1% | 0.72 to 0.99 (5) | 1.00 to 1.00 (1) |
| Oesophagus | Other cancers | 1923/3746 (51%) | 57/2033 (3%) | 0 to 21% | 0.89 to 0.99 (8) | 1.00 to 1.00 (1) |
| Bladder | Benign patients | 24/338 (7%) | 41/1483 (3%) | 0 to 6% | 0.47 to 0.85 (5) | 0.47 to 0.85 (5) |
| Bladder | Other cancers | 233/3740 (6%) | 160/2033 (8%) | 0 to 29% | 0.40 to 0.68 (8) | 0.40 to 0.68 (8) |
| Liver | Benign patients | 39/338 (12%) | 2/1483 (0%) | 0 to 0% | 0.45 to 0.99 (5) | 0.45 to 0.95 (3) |
| Liver | Other cancers | 1747/3608 (48%) | 10/2033 (0%) | 0 to 2% | 0.75 to 1.00 (8) | 0.77 to 1.00 (7) |
| Stomach | Benign patients | 21/338 (6%) | 27/1483 (2%) | 0 to 3% | 0.51 to 0.84 (5) | 0.55 to 0.73 (2) |
| Stomach | Other cancers | 542/3462 (16%) | 186/2033 (9%) | 0 to 82% | 0.38 to 0.84 (8) | 0.37 to 0.83 (7) |
| Glioma | Benign patients | 15/338 (4%) | 21/1483 (1%) | 0 to 3% | 0.56 to 0.85 (5) | 0.56 to 0.80 (3) |
| Glioma | Other cancers | 344/3758 (9%) | 91/2033 (4%) | 0 to 18% | 0.65 to 0.87 (8) | 0.65 to 0.86 (8) |
| Ovary | Benign patients | 78/338 (23%) | 1/1483 (0%) | 0 to 0% | 0.92 to 1.00 (5) | 0.93 to 1.00 (2) |
| Ovary | Other cancers | 2291/3560 (64%) | 3/1452 (0%) | 0 to 1% | 0.96 to 1.00 (7) | 0.95 to 1.00 (6) |
| Breast 2016 | Benign patients | 265/338 (78%) | 326/1483 (22%) | 10 to 32% | 0.82 to 0.99 (5) | 0.86 to 0.99 (4) |
| Breast 2016 | Other cancers | 2092/3156 (66%) | 342/2033 (17%) | 2 to 32% | 0.67 to 0.94 (8) | 0.67 to 0.94 (8) |
| Lung 2020 | Benign patients | 71/338 (21%) | 37/1483 (2%) | 0 to 6% | 0.75 to 0.98 (5) | 0.89 to 0.89 (1) |
| Lung 2020 | Other cancers | 1360/3745 (36%) | 53/2033 (3%) | 0 to 6% | 0.85 to 1.00 (8) | 0.86 to 0.90 (2) |
| Pancreatic and biliary | Benign patients | 31/338 (9%) | 6/1483 (0%) | 0 to 1% | 0.24 to 0.84 (5) | 0.24 to 0.84 (5) |
| Pancreatic and biliary | Other cancers | 639/3758 (17%) | 26/2033 (1%) | 0 to 8% | 0.43 to 0.92 (8) | 0.43 to 0.92 (8) |
| miRBiT | Benign patients | 338/338 (100%) | 10/1483 (1%) | 0 to 2% | 0.99 to 1.00 (5) | 0.99 to 1.00 (5) |
| miRBiT | Other cancers | 3740/3758 (100%) | 9/2033 (0%) | 0 to 2% | 0.97 to 1.00 (8) | 0.97 to 1.00 (8) |
| Thirteen cancer types | Benign patients | 313/338 (93%) | 2/1483 (0%) | 0 to 0% | 0.97 to 1.00 (5) | 1.00 to 1.00 (2) |
| Rebuilt four-microRNA model | Benign patients | 27/338 (8%) | 2/1483 (0%) | 0 to 1% | 0.12 to 1.00 (5) | 1.00 to 1.00 (1) |
| Oesophagus, four pairs | Benign patients | 22/338 (7%) | 0/1483 (0%) | 0 to 0% | 0.81 to 1.00 (5) | 1.00 to 1.00 (1) |
| Prostate | Benign patients | 174/338 (51%) | 18/1483 (1%) | 0 to 2% | 0.85 to 0.99 (5) | 0.85 to 0.99 (5) |
| Five pairs, glioma | Benign patients | 313/338 (93%) | 4/1483 (0%) | 0 to 1% | 0.85 to 0.99 (5) | 0.85 to 0.99 (5) |
| Thirteen pairs, ovary | Benign patients | 40/338 (12%) | 1/1483 (0%) | 0 to 0% | 0.50 to 1.00 (5) | 0.51 to 0.54 (2) |
| One microRNA, stomach | Benign patients | 24/338 (7%) | 0/1483 (0%) | 0 to 0% | 0.50 to 0.77 (5) | 0.51 to 0.53 (2) |

### Both storage routes by scan month

| Group of the -20 °C route | Scanned | Oesophagus | Bladder | Liver | Stomach | miRBiT |
| --- | --- | --- | --- | --- | --- | --- |
| Benign patients | 2015-03 | 9/123, 0/596; 0.87 | 10/123, 0/596; 0.85 | 20/123, 1/596; 0.94 | 7/123, 15/596; 0.73 | 123/123, 4/596; 1.00 |
| Benign patients | 2015-04 | 0/20, 0/62; 0.94 | 1/20, 0/62; 0.53 | 0/20, 0/62; 0.86 | 3/20, 0/62; 0.84 | 20/20, 0/62; 1.00 |
| Benign patients | 2015-05 | 5/129, 0/158; 0.88 | 7/129, 1/158; 0.47 | 3/129, 0/158; 0.59 | 9/129, 3/158; 0.58 | 129/129, 3/158; 0.99 |
| Benign patients | 2015-06 | 0/38, 0/86; 0.72 | 0/38, 4/86; 0.54 | 0/38, 0/86; 0.45 | 2/38, 2/86; 0.51 | 38/38, 1/86; 0.99 |
| Benign patients | 2016-12 | 16/28, 4/581; 0.99 | 6/28, 36/581; 0.72 | 16/28, 1/581; 0.99 | 0/28, 7/581; 0.78 | 28/28, 2/581; 1.00 |
| Other cancers | 2015-04 | 178/778, 0/62; 0.94 | 17/778, 0/62; 0.68 | 132/778, 0/62; 0.93 | 45/778, 0/62; 0.80 | 774/778, 0/62; 1.00 |
| Other cancers | 2015-05 | 127/583, 0/158; 0.90 | 24/583, 1/158; 0.50 | 62/583, 0/158; 0.75 | 18/583, 3/158; 0.61 | 580/583, 3/158; 0.99 |
| Other cancers | 2015-06 | 181/389, 0/86; 0.91 | 29/389, 4/86; 0.58 | 232/389, 0/86; 0.91 | 65/389, 2/86; 0.70 | 389/389, 1/86; 0.99 |
| Other cancers | 2015-07 | 362/412, 6/461; 0.98 | 12/412, 5/461; 0.59 | 229/262, 3/461; 1.00 | 30/412, 9/461; 0.74 | 412/412, 1/461; 1.00 |
| Other cancers | 2015-09 | 360/384, 5/109; 0.98 | 14/396, 0/109; 0.53 | 362/396, 0/109; 1.00 | 174/396, 7/109; 0.83 | 396/396, 0/109; 1.00 |
| Other cancers | 2016-01 | 454/545, 39/190; 0.89 | 23/545, 1/190; 0.59 | 500/545, 3/190; 0.99 | 139/249, 155/190; 0.38 | 544/545, 0/190; 1.00 |
| Other cancers | 2016-09 | 171/502, 3/386; 0.94 | 94/484, 113/386; 0.40 | 171/502, 3/386; 0.98 | 65/502, 3/386; 0.84 | 502/502, 2/386; 1.00 |
| Other cancers | 2016-12 | 90/153, 4/581; 0.99 | 20/153, 36/581; 0.61 | 59/153, 1/581; 0.98 | 6/153, 7/581; 0.70 | 143/153, 2/581; 0.97 |

### Direction of the microRNAs of three published models

| Source | MicroRNA | Cancers of the -80 °C route | Cancers of the -20 °C route, against benign patients | Cancers of the -20 °C route, against others |
| --- | --- | --- | --- | --- |
| [p055] | miR-5100 | 0.52 (0.44 to 0.60) | not counted | 0.83 (0.81 to 0.84) |
| [p055] | miR-1343-3p | 0.45 (0.35 to 0.55) | not counted | 0.68 (0.67 to 0.70) |
| [p055] | miR-6087 | 0.80 (0.74 to 0.87) | not counted | 0.18 (0.17 to 0.19) |
| [p001] | miR-125b-1-3p | 0.03 (0.01 to 0.05) | 0.47 (0.44 to 0.50) | 0.19 (0.18 to 0.21) |
| [p001] | miR-4648 | 0.72 (0.65 to 0.78) | 0.56 (0.53 to 0.59) | 0.08 (0.07 to 0.10) |
| [p001] | miR-3201 | 0.52 (0.50 to 0.54) | 0.46 (0.43 to 0.49) | 0.88 (0.88 to 0.89) |
| [p799] | miR-23b-3p | 0.89 (0.85 to 0.93) | 0.52 (0.48 to 0.55) | 0.85 (0.82 to 0.87) |
| [p799] | miR-92a-3p | 0.93 (0.90 to 0.95) | 0.50 (0.47 to 0.53) | 0.86 (0.84 to 0.88) |
| [p799] | miR-191-5p | 0.92 (0.89 to 0.95) | 0.48 (0.45 to 0.52) | 0.92 (0.91 to 0.94) |

### Ranking in GSE59856 by slide series

| Index | Own cancers | Compared with | Samples | AUC |
| --- | --- | --- | --- | --- |
| Oesophagus | 50 | Volunteers, early | 150 | 0.94 (0.90 to 0.97) |
| Oesophagus | 50 | Benign patients, late | 21 | 0.63 (0.48 to 0.78) |
| Oesophagus | 50 | Other cancers, late | 150 | 0.57 (0.49 to 0.65) |
| Liver | 50 | Volunteers, early | 150 | 0.90 (0.86 to 0.95) |
| Liver | 50 | Benign patients, late | 21 | 0.50 (0.34 to 0.65) |
| Liver | 50 | Other cancers, late | 150 | 0.51 (0.42 to 0.59) |
| Stomach | 50 | Volunteers, early | 150 | 0.02 (0.01 to 0.03) |
| Stomach | 50 | Benign patients, late | 21 | 0.50 (0.34 to 0.66) |
| Stomach | 50 | Other cancers, late | 150 | 0.49 (0.39 to 0.58) |
| Pancreatic and biliary | 97 | Volunteers, series SH3XA | 23 | 1.00 (0.99 to 1.00) |
| Pancreatic and biliary | 40 | Volunteers, series SH3XF | 34 | 0.98 (0.96 to 1.00) |
| Pancreatic and biliary | 19 | Volunteers, series SH3XG | 53 | 0.96 (0.91 to 1.00) |
| Pancreatic and biliary | 39 | Volunteers, series SH3XM | 15 | 0.97 (0.92 to 1.00) |
| Thirteen cancer types | 400 | All cancers, volunteers | 150 | 0.25 (0.21 to 0.29) |
| Thirteen cancer types | 400 | All cancers, benign patients | 21 | 0.77 (0.67 to 0.85) |
| Thirteen cancer types | 200 | Early cancers, volunteers | 150 | 0.40 (0.34 to 0.46) |
| Thirteen cancer types | 200 | Late cancers, volunteers | 150 | 0.10 (0.07 to 0.13) |
| Thirteen cancer types | 200 | Late cancers, benign patients | 21 | 0.63 (0.50 to 0.75) |
| Four pairs, oesophagus | 50 | Volunteers | 150 | 0.61 (0.55 to 0.67) |
| Four pairs, oesophagus | 50 | Benign patients, late | 21 | 0.56 (0.46 to 0.65) |
| Four pairs, oesophagus | 50 | Other cancers, late | 150 | 0.54 (0.48 to 0.62) |

### Calls in GSE59856 by group and slide series

| Group and part | Oesophagus | Bladder | Liver | Stomach | Glioma | Ovary | Breast 2016 | Lung 2020 | Pancreatic and biliary | miRBiT | miR-4257 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Biliary tract cancer, early | 24/98 | 3/98 | 1/98 | 27/98 | 0/98 | 1/98 | 30/98 | 56/98 | 78/98 | 9/98 | 6.7 |
| Healthy control, early | 1/150 | 0/150 | 0/150 | 91/150 | 0/150 | 0/150 | 2/150 | 25/150 | 0/150 | 0/150 | 7.0 |
| Liver cancer, early | 1/2 | 0/2 | 0/2 | 1/2 | 0/2 | 0/2 | 1/2 | 1/2 | 1/2 | 0/2 | 6.9 |
| Pancreatic cancer, early | 18/100 | 2/99 | 3/99 | 36/100 | 1/100 | 1/100 | 32/99 | 64/100 | 89/100 | 6/98 | 6.7 |
| Benign pancreatic or biliary tract diseases, late | 1/21 | 0/21 | 0/21 | 0/21 | 0/21 | 0/21 | 11/21 | 2/21 | 6/21 | 0/21 | 5.6 |
| Colon cancer, late | 3/50 | 0/50 | 0/50 | 0/50 | 1/50 | 0/50 | 29/50 | 3/50 | 12/50 | 0/50 | 5.4 |
| Esophagus cancer, late | 1/49 | 0/49 | 0/50 | 0/49 | 0/50 | 0/50 | 35/50 | 1/50 | 10/50 | 0/50 | 6.0 |
| Liver cancer, late | 2/50 | 0/50 | 1/50 | 0/50 | 0/50 | 0/50 | 19/50 | 3/50 | 4/50 | 1/50 | 5.8 |
| Stomach cancer, late | 2/50 | 0/50 | 1/50 | 0/50 | 1/50 | 0/50 | 24/50 | 2/50 | 4/50 | 0/50 | 5.6 |

### Benign patients called cancer by type of disease

| Model | Samples from | Prostate | Bone and soft tissue | Breast and ovary |
| --- | --- | --- | --- | --- |
| miRBiT | nine series | 241/241 | 288/288 | 59/59 |
| Lung 2020 | nine series | 9/241 | 63/288 | 8/59 |
| Four-microRNA model (rebuilt) | nine series | 0/241 | 0/288 | 27/59 |
| Oesophagus | GSE211692 | 19/230 | 11/279 | 19/59 |
| Bladder | GSE211692 | 0/230 | 17/279 | 7/59 |
| Liver | GSE211692 | 0/230 | 22/279 | 17/59 |
| Stomach | GSE211692 | 5/230 | 18/279 | 3/59 |
| Glioma | GSE211692 | 20/230 | 6/279 | 9/59 |
| Ovary | GSE211692 | 112/230 | 42/279 | 36/59 |
| Breast 2016 | GSE211692 | 212/230 | 212/279 | 53/59 |
| Pancreatic and biliary | GSE211692 | 6/230 | 31/279 | 0/59 |

### The two rebuilt models for several cancers

| Part or count | Model of [p804] | Model of [p811] |
| --- | --- | --- |
| MicroRNAs and weights | miR-5100 48.7454, miR-1343-3p 29.9463, miR-1290 24.5861, miR-4787-3p 21.6346 | miR-5100 84.5365, miR-1228-5p -82.5237, miR-8073 80.7914, miR-663a 76.8893 |
| Lowest and highest weighted sum | 553.5004, 1610.0832 | 715.6862, 2475.4326 |
| Cut-off | 6 | 5.3 |
| Sensitivity / specificity, published | 0.990 / 0.990 | 0.958 / 0.992 |
| Sensitivity / specificity, ours | 0.992 / 0.990 | 0.937 / 0.987 |
| GSE211692, cancers without breast cancer, -20 °C | 6,244/7,695 | 6,664/7,847 |
| GSE59856, cancers, -80 °C | 0/398 | 0/397 |
| GSE59856, volunteers, -80 °C | 0/150 | 0/150 |
| GSE201359, urothelial cancers, -80 °C | 0/78 | 0/127 |
| GSE73002, breast cancers, -20 °C | 1/1,206 | 70/1,206 |
| GSE73002, breast cancers, -80 °C | 0/74 | 0/74 |
| GSE211692, benign patients, -20 °C | 27/568 | 33/443 |
| GSE211692, outside controls, -80 °C | 40/4,541 | 11/3,354 |
| 200 draws: entry condition passed | 190 | 189 |
| 200 draws: cancers of GSE211692 without breast cancer | 5,511 to 6,937 of 7,695 | 7,680 to 8,927 of 9,246 |
| 200 draws: cancers of GSE59856 | 0 to 0 of 398 | 0 to 9 of 397 |
| 200 draws: volunteers of GSE59856 | 0 to 0 of 150 | 0 to 0 of 150 |
| 200 draws: benign patients | 23 to 74 of 568 | 29 to 329 of 568 |
| 200 draws: outside controls | 13 to 225 of 4,541 | 14 to 111 of 4,541 |

### Pair classifier in benign types left out of training

| Type left out | Model | Sensitivity | Specificity | Balanced accuracy |
| --- | --- | --- | --- | --- |
| Prostate | Pair classifier | 0.71 | 0.66 | 0.68 |
| Prostate | miRBiT | 1.00 | 0.00 | 0.50 |
| Bone and soft tissue | Pair classifier | 0.72 | 0.87 | 0.79 |
| Bone and soft tissue | miRBiT | 1.00 | 0.00 | 0.50 |
| Breast and ovary | Pair classifier | 0.84 | 0.53 | 0.68 |
| Breast and ovary | miRBiT | 1.00 | 0.00 | 0.50 |

### Further printed rules

| Rule | Source | Dataset | Published | Ours | Equal calls, release 20 and 21 |
| --- | --- | --- | --- | --- | --- |
| Prostate index | [p850] | GSE112264 | 0.900 / 0.900 | 0.909 / 0.929 | 93.5% |
| Five pairs, glioma | [p818] | GSE139031 | 1.000 / 1.000 | 1.000 / 1.000 | 98.3% |
| Thirteen pairs, ovary | [p820] | GSE113486 | 0.975 / 1.000 | 0.975 / 1.000 | 99.9% |
| One microRNA, stomach | [p795] | GSE113486 | 1.000 / 1.000 | 1.000 / 1.000 | 99.8% |
| Four pairs, oesophagus | [p812] | GSE106817 | 0.966 / - | 0.966 / - | 99.9% |
| Four pairs, oesophagus | [p812] | GSE112264 | 0.920 / - | 0.920 / - | 99.9% |
| Thirteen cancer types | [p809] | GSE106817, GSE112264, GSE113486, GSE113740 | 0.977 / 0.941 | 0.989 / 0.934 | 99.8% |

### Samples called cancer by the further printed rules

| Group | Prostate index | Five pairs, glioma | Five pairs, strict reading | Thirteen pairs, ovary | One microRNA, stomach | Four pairs, oesophagus | Thirteen cancer types | Four microRNAs, rebuilt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| GSE211692, all cancers, -20 °C | 7,753/9,921 | 9,320/9,921 | 9,774/9,921 | 8,185/9,921 | 5,615/9,921 | 7,747/9,921 | 9,778/9,921 | 7,785/9,921 |
| GSE211692, stomach cancer, -20 °C | 1,119/1,418 | 1,369/1,418 | 1,405/1,418 | 1,330/1,418 | 1,412/1,418 | 1,362/1,418 | 1,412/1,418 | 1,413/1,418 |
| GSE211692, prostate cancer, -20 °C | 936/1,027 | 870/1,027 | 977/1,027 | 860/1,027 | 670/1,027 | 587/1,027 | 1,023/1,027 | 924/1,027 |
| GSE211692, oesophageal cancer, -20 °C | 471/566 | 555/566 | 562/566 | 560/566 | 90/566 | 552/566 | 563/566 | 475/566 |
| GSE211692, cancers of the type of the rule, not in its own dataset, -20 °C | 201/218 | 201/201 | 201/201 | 8/8 | 1,297/1,303 | none | 6,433/6,538 | 6,244/7,695 |
| GSE211692, benign patients, cancer hospital, -20 °C | 191/568 | 537/568 | 560/568 | 81/568 | 201/568 | 25/568 | 543/568 | 27/568 |
| GSE211692, outside controls, -80 °C | 120/4,541 | 17/4,541 | 74/4,541 | 9/4,541 | 8/4,541 | 8/4,541 | 17/4,541 | 40/4,541 |
| GSE59856, benign pancreatic or biliary tract diseases, -80 °C | 0/21 | 0/21 | 2/21 | 0/21 | 0/21 | 0/21 | 0/21 | 0/21 |
| GSE59856, biliary tract cancer, -80 °C | 0/98 | 15/98 | 43/98 | 1/98 | 20/98 | 1/98 | 1/98 | 0/98 |
| GSE59856, colon cancer, -80 °C | 0/50 | 2/50 | 9/50 | 0/50 | 0/50 | 0/50 | 0/50 | 0/50 |
| GSE59856, esophagus cancer, -80 °C | 0/50 | 5/50 | 16/50 | 0/50 | 0/50 | 0/50 | 0/50 | 0/50 |
| GSE59856, healthy control, -80 °C | 0/150 | 0/150 | 0/150 | 0/150 | 38/150 | 0/150 | 0/150 | 0/150 |
| GSE59856, liver cancer, -80 °C | 0/52 | 3/52 | 9/52 | 0/51 (1 blank) | 0/52 | 1/51 (1 blank) | 1/52 | 0/51 (1 blank) |
| GSE59856, pancreatic cancer, -80 °C | 0/100 | 11/100 | 36/100 | 4/99 (1 blank) | 16/99 (1 blank) | 4/100 | 1/100 | 0/99 (1 blank) |
| GSE59856, stomach cancer, -80 °C | 0/50 | 1/50 | 3/50 | 0/50 | 0/50 | 0/50 | 0/50 | 0/50 |
| GSE201359, urothelial cancer, -80 °C | 0/19 (109 blank) | 0/93 (35 blank) | 2/93 (35 blank) | 0/75 (53 blank) | 22/128 | 0/36 (92 blank) | 0/127 (1 blank) | 0/78 (50 blank) |
| GSE201359, healthy volunteers, -80 °C | 0/1 (29 blank) | 0/30 | 0/30 | 0/30 | 0/30 | 0/29 (1 blank) | 0/30 | 0/30 |
| GSE201359, diabetes patients, -80 °C | 0/4 (16 blank) | 0/20 | 0/20 | 0/20 | 16/20 | 0/14 (6 blank) | 0/20 | 0/20 |
| GSE73002, breast cancer, all, -20 °C | 817/1,204 (2 blank) | 1,108/1,204 (2 blank) | 1,184/1,204 (2 blank) | 52/1,203 (3 blank) | 50/1,206 | 6/1,205 (1 blank) | 1,144/1,206 | 1/1,206 |
| GSE73002, breast cancer, all, -80 °C | 0/74 | 0/74 | 1/74 | 0/74 | 0/74 | 0/74 | 0/74 | 0/74 |
| GSE73002, breast cancer, September 2014, -20 °C | 1/10 | 9/10 | 10/10 | 0/10 | 4/10 | 0/10 | 9/10 | 1/10 |
| GSE73002, breast cancer, September 2014, -80 °C | 0/19 | 0/19 | 0/19 | 0/19 | 0/19 | 0/19 | 0/19 | 0/19 |
| GSE73002, breast cancer, May 2015, -20 °C | 112/175 | 161/175 | 170/175 | 10/174 (1 blank) | 1/175 | 1/175 | 165/175 | 0/175 |
| GSE73002, breast cancer, May 2015, -80 °C | 0/55 | 0/55 | 1/55 | 0/55 | 0/55 | 0/55 | 0/55 | 0/55 |
| GSE73002, breast cancer, 8 May 2015, -20 °C | 38/50 | 48/50 | 49/50 | 7/50 | 0/50 | 1/50 | 50/50 | 0/50 |
| GSE73002, breast cancer, 8 May 2015, -80 °C | 0/7 | 0/7 | 0/7 | 0/7 | 0/7 | 0/7 | 0/7 | 0/7 |
| GSE73002, benign breast disease, September 2014, -20 °C | 0/8 | 5/8 | 8/8 | 0/8 | 3/8 | 0/8 | 7/8 | 0/8 |
| GSE73002, 51 prostate cancers and 42 benign patients, -80 °C | 0/93 | 0/93 | 0/93 | 0/93 | 0/93 | 0/93 | 0/93 | 0/93 |

### Twelve printed rules for urothelial cancer

| Rule | Printed, training | Printed, validation | Ours, all samples | Entry condition | Bladder cancer, -20 °C | Benign patients, -20 °C | Outside controls, -80 °C | Breast cancer GSE73002, -20 °C | Breast cancer GSE73002, -80 °C | Cancers GSE59856, -80 °C | Volunteers GSE59856, -80 °C | AUC, bladder cancer against benign patients |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| miR-1273g-3p | 0.87 / 0.92 | 0.81 / 0.96 | 0.77 / 0.94 | passed | 11/399 (3%) | 156/568 (27%) | 3776/4541 (83%) | 384/1206 (32%) | 65/74 (88%) | 140/400 (35%) | 52/150 (35%) | 0.25 (0.22 to 0.28) |
| miR-1343-5p | 0.81 / 0.88 | 0.83 / 0.68 | 0.90 / 0.62 | failed | 27/399 (7%) | 38/568 (7%) | 2729/4541 (60%) | 25/1206 (2%) | 74/74 (100%) | 246/399 (62%) | 95/150 (63%) | 0.56 (0.53 to 0.60) |
| miR-6778-5p | 0.84 / 0.84 | not printed | 0.70 / 0.90 | failed | 378/399 (95%) | 498/568 (88%) | 4460/4541 (98%) | 971/1206 (81%) | 62/74 (84%) | 159/400 (40%) | 83/150 (55%) | 0.63 (0.59 to 0.66) |
| miR-619-5p | 0.86 / 0.84 | not printed | 0.76 / 0.84 | failed | 68/399 (17%) | 284/568 (50%) | 3583/4541 (79%) | 555/1206 (46%) | 39/74 (53%) | 42/400 (10%) | 29/150 (19%) | 0.31 (0.28 to 0.35) |
| miR-4732-5p | 0.78 / 0.88 | not printed | 0.60 / 0.92 | failed | 69/399 (17%) | 127/568 (22%) | 4392/4541 (97%) | 240/1206 (20%) | 55/74 (74%) | 38/399 (10%) | 13/150 (9%) | 0.55 (0.52 to 0.59) |
| miR-6087 | 0.60 / 1.00 | 0.59 / 0.84 | 0.84 / 0.50 | failed | 71/399 (18%) | 542/568 (95%) | 2783/4541 (61%) | 1190/1204 (99%) | 64/74 (86%) | 244/400 (61%) | 108/150 (72%) | 0.03 (0.02 to 0.04) |
| miR-8071 | 0.59 / 0.96 | not printed | 0.73 / 0.74 | failed | 128/399 (32%) | 341/568 (60%) | 3627/4541 (80%) | 763/1206 (63%) | 4/74 (5%) | 5/400 (1%) | 1/150 (1%) | 0.30 (0.27 to 0.34) |
| miR-6768-5p | 0.76 / 0.92 | not printed | 0.77 / 0.70 | failed | 363/399 (91%) | 487/568 (86%) | 4475/4541 (99%) | 889/1206 (74%) | 74/74 (100%) | 362/400 (90%) | 150/150 (100%) | 0.50 (0.47 to 0.54) |
| miR-4433a-3p | 0.56 / 0.96 | not printed | 0.59 / 0.94 | passed | 81/399 (20%) | 114/568 (20%) | 2445/4541 (54%) | not in the public data | not in the public data | 42/400 (10%) | 87/150 (58%) | 0.49 (0.46 to 0.53) |
| miR-7641 | 0.59 / 0.92 | not printed | 0.61 / 0.80 | failed | 237/399 (59%) | 311/568 (55%) | 3907/4541 (86%) | 569/1206 (47%) | 67/74 (91%) | 362/400 (90%) | 31/150 (21%) | 0.53 (0.50 to 0.57) |
| miR-4454 | 0.68 / 0.84 | not printed | 0.71 / 0.80 | passed | 2/399 (1%) | 29/568 (5%) | 3432/4541 (76%) | 57/1205 (5%) | 33/74 (45%) | 4/399 (1%) | 0/150 (0%) | 0.19 (0.16 to 0.22) |
| miR-1260a | 0.70 / 0.84 | not printed | 0.70 / 0.82 | passed | 38/399 (10%) | 72/568 (13%) | 3480/4541 (77%) | 229/1206 (19%) | 58/74 (78%) | 91/400 (23%) | 6/150 (4%) | 0.47 (0.44 to 0.51) |

### Source audit with all sources and without training samples

| Model | Samples | Cancer hospital | Yokohama clinic | Geriatrics centre | Source not stated | Difference in points (95% interval) | p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| miRBiT | all samples | 594/594 (100%) | 9/1972 (0%) | 9/2782 (0%) | 48/1165 (4%) | 99.6 (99.4 to 99.8) | 0.0001 |
| miRBiT | without training samples | 28/28 (100%) | none | 1/213 (0%) | 13/29 (45%) | 99.5 (98.6 to 100.0) | 0.0001 |
| Lung 2020 | all samples | 83/594 (14%) | 15/1972 (1%) | 105/2782 (4%) | 31/1165 (3%) | 11.4 (8.7 to 14.2) | 0.0001 |
| Lung 2020 | without training samples | 77/397 (19%) | 0/1 (0%) | 105/2782 (4%) | 31/1160 (3%) | 15.6 (11.8 to 19.6) | 0.0001 |
| Four-microRNA model (rebuilt) | all samples | 27/594 (5%) | 21/1972 (1%) | 19/2782 (1%) | 10/1165 (1%) | 3.7 (2.0 to 5.5) | 0.0001 |
| Four-microRNA model (rebuilt) | without training samples | 27/491 (5%) | 21/1868 (1%) | 19/2782 (1%) | 10/1165 (1%) | 4.6 (2.6 to 6.8) | 0.0001 |

### Ranking inside one storage route

| Model | Route | Series | Compared with | Scan month | Cancers | Others | AUC |
| --- | --- | --- | --- | --- | --- | --- | --- |
| miRBiT | -20 °C | GSE211692 | Benign patients | all months | 9,921 | 568 | 0.51 (0.50 to 0.51) |
| miRBiT | -20 °C | GSE211692 | Benign patients | 2015-04 | 778 | 20 | 0.49 (0.46 to 0.55) |
| miRBiT | -20 °C | GSE211692 | Benign patients | 2015-05 | 583 | 129 | 0.49 (0.47 to 0.52) |
| miRBiT | -20 °C | GSE211692 | Benign patients | 2015-06 | 389 | 38 | 0.53 (0.49 to 0.59) |
| miRBiT | -20 °C | GSE211692 | Benign patients | 2016-12 | 153 | 28 | 0.44 (0.40 to 0.49) |
| miRBiT | both | GSE211692 | Outside controls, -80 °C | all months | 9,921 | 4,541 | 1.00 (1.00 to 1.00) |
| Thirteen cancer types | -20 °C | GSE211692 | Benign patients | all months | 9,921 | 568 | 0.72 (0.70 to 0.74) |
| Thirteen cancer types | -20 °C | GSE211692 | Benign patients | 2015-04 | 778 | 20 | 0.43 (0.31 to 0.56) |
| Thirteen cancer types | -20 °C | GSE211692 | Benign patients | 2015-05 | 583 | 129 | 0.55 (0.49 to 0.61) |
| Thirteen cancer types | -20 °C | GSE211692 | Benign patients | 2015-06 | 389 | 38 | 0.75 (0.68 to 0.82) |
| Thirteen cancer types | -20 °C | GSE211692 | Benign patients | 2016-12 | 153 | 28 | 0.42 (0.33 to 0.51) |
| Thirteen cancer types | both | GSE211692 | Outside controls, -80 °C | all months | 9,921 | 4,541 | 1.00 (1.00 to 1.00) |
| Four-microRNA model (rebuilt) | -20 °C | GSE211692 | Benign patients | all months | 7,695 | 381 | 0.92 (0.90 to 0.93) |
| Four-microRNA model (rebuilt) | -20 °C | GSE211692 | Benign patients | 2015-05 | 391 | 77 | 0.72 (0.66 to 0.77) |
| Four-microRNA model (rebuilt) | -20 °C | GSE211692 | Benign patients | 2016-12 | 153 | 28 | 0.31 (0.22 to 0.41) |
| Four-microRNA model (rebuilt) | both | GSE211692 | Outside controls, -80 °C | all months | 7,695 | 2,570 | 0.96 (0.95 to 0.96) |
| miRBiT | -80 °C | GSE59856 | Volunteers | not known | 398 | 150 | 0.32 (0.28 to 0.36) |
| miRBiT | -80 °C | GSE59856 | Benign patients | not known | 398 | 21 | 0.60 (0.52 to 0.67) |
| miRBiT | -80 °C | GSE59856 | Early cancers, volunteers | not known | 198 | 150 | 0.50 (0.44 to 0.54) |
| miRBiT | -80 °C | GSE59856 | Late cancers, benign patients | not known | 200 | 21 | 0.45 (0.37 to 0.52) |
| miRBiT | -80 °C | GSE201359 | Controls | all months | 128 | 50 | 0.43 (0.35 to 0.51) |
| miRBiT | -80 °C | GSE73002 | People without cancer | all months | 74 | 2,683 | 0.48 (0.47 to 0.50) |
| miRBiT | -80 °C | GSE73002 | People without cancer, without GSE211692 | all months | 74 | 1,894 | 0.47 (0.46 to 0.50) |
| miRBiT | -20 °C | GSE73002 | Benign breast disease | all months | 1,205 | 54 | 0.54 (0.49 to 0.60) |
| miRBiT | -20 °C | GSE73002 | Benign breast disease, without GSE211692 | all months | 660 | 13 | 0.72 (0.60 to 0.85) |
| miRBiT | -20 °C | GSE73002 | Benign breast disease, only GSE211692 | all months | 545 | 41 | 0.51 (0.48 to 0.54) |
| miRBiT | -20 °C | GSE73002 | Benign breast disease | 3 September 2014 | 10 | 8 | 0.76 (0.57 to 0.91) |
| Thirteen cancer types, without its datasets | -20 °C | GSE211692 | Benign patients | all months | 6,538 | 82 | 0.85 (0.83 to 0.88) |
| Thirteen cancer types, without its datasets | -20 °C | GSE211692 | Benign patients | 2015-05 | 397 | 34 | 0.61 (0.53 to 0.69) |
| Thirteen cancer types, without its datasets | -20 °C | GSE211692 | Benign patients | 2015-06 | 352 | 9 | 0.63 (0.48 to 0.77) |

### Votes of miRBiT

| Group | 0 votes | 1 vote | 2 votes | 3 votes | 4 votes |
| --- | --- | --- | --- | --- | --- |
| Cancers, GSE211692 | 0 | 4 | 33 | 312 | 9,572 |
| Benign patients, GSE211692 | 0 | 0 | 3 | 23 | 542 |
| Outside controls, GSE211692 | 4,307 | 198 | 28 | 6 | 2 |
| Cancers, GSE59856 | 266 | 99 | 19 | 9 | 5 |
| Volunteers, GSE59856 | 37 | 113 | 0 | 0 | 0 |
| Benign patients, GSE59856 | 18 | 3 | 0 | 0 | 0 |
| Cancers, GSE201359 | 91 | 36 | 1 | 0 | 0 |
| Controls, GSE201359 | 29 | 20 | 1 | 0 | 0 |
| Breast cancers, -80 °C, GSE73002 | 72 | 2 | 0 | 0 | 0 |
| People without cancer, -80 °C, GSE73002 | 2,522 | 139 | 15 | 5 | 2 |
| Breast cancers, -20 °C, GSE73002 | 0 | 2 | 30 | 87 | 1,086 |
| People without cancer, -20 °C, GSE73002 | 0 | 0 | 1 | 9 | 44 |

### Measures of the training experiment

| Unseen benign type | Training controls | Attempt | Sensitivity | Specificity, unseen type | Specificity, outside controls | Brier score | Calibration slope |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Prostate | `mixed_controls` | attempt 1 | 0.96 | 0.25 | 1.00 | 0.088 | 0.39 |
| Prostate | `mixed_controls` | attempt 2 | 0.61 | 0.97 | 1.00 | not computed | not computed |
| Prostate | `outside_only` | attempt 1 | 1.00 | 0.00 | 1.00 | 0.104 | 0.15 |
| Prostate | `outside_only` | attempt 2 | 1.00 | 0.00 | 1.00 | not computed | not computed |
| Prostate | `hospital_only` | attempt 1 | 0.93 | 0.45 | 0.12 | 0.091 | 0.35 |
| Prostate | `hospital_only` | attempt 2 | 0.69 | 0.96 | 0.73 | not computed | not computed |
| Bone and soft tissue | `mixed_controls` | attempt 1 | 0.99 | 0.04 | 1.00 | 0.114 | 0.39 |
| Bone and soft tissue | `mixed_controls` | attempt 2 | 0.63 | 0.85 | 1.00 | not computed | not computed |
| Bone and soft tissue | `outside_only` | attempt 1 | 1.00 | 0.00 | 1.00 | 0.122 | 0.23 |
| Bone and soft tissue | `outside_only` | attempt 2 | 1.00 | 0.01 | 1.00 | not computed | not computed |
| Bone and soft tissue | `hospital_only` | attempt 1 | 0.98 | 0.10 | 0.03 | 0.110 | 0.32 |
| Bone and soft tissue | `hospital_only` | attempt 2 | 0.65 | 0.82 | 0.60 | not computed | not computed |
| Breast and ovary | `mixed_controls` | attempt 1 | 0.98 | 0.03 | 1.00 | 0.038 | 0.25 |
| Breast and ovary | `mixed_controls` | attempt 2 | 0.55 | 0.87 | 1.00 | not computed | not computed |
| Breast and ovary | `outside_only` | attempt 1 | 1.00 | 0.00 | 1.00 | 0.029 | 0.02 |
| Breast and ovary | `outside_only` | attempt 2 | 1.00 | 0.00 | 1.00 | not computed | not computed |
| Breast and ovary | `hospital_only` | attempt 1 | 0.97 | 0.08 | 0.12 | 0.047 | 0.23 |
| Breast and ovary | `hospital_only` | attempt 2 | 0.56 | 0.90 | 0.90 | not computed | not computed |

### Cancers found by age and sex, further models

| Group | miRBiT | Thirteen cancer types | Rebuilt four-microRNA model | Oesophagus, four pairs | One microRNA, stomach |
| --- | --- | --- | --- | --- | --- |
| All | 9897/9921; 16/398 | 6433/6538; 3/400 | 6244/7695; 0/398 | 552/566; 0/50 | 1412/1418; 0/50 |
| Men | 5996/6005; 9/274 | 4008/4064; 1/276 | 4280/5126; 0/274 | 460/471; 0/44 | 998/1002; 0/31 |
| Women | 3901/3916; 7/124 | 2425/2474; 2/124 | 1964/2569; 0/124 | 92/95; 0/6 | 414/416; 0/19 |
| Below 60 | 2942/2953; 1/69 | 1949/1976; 0/70 | 1699/2155; 0/70 | 109/111; 0/9 | 366/369; 0/10 |
| 60 to 69 | 3621/3628; 6/132 | 2336/2378; 0/132 | 2360/2876; 0/132 | 244/250; 0/17 | 523/525; 0/16 |
| 70 and older | 3331/3337; 8/144 | 2145/2181; 2/145 | 2185/2664; 0/144 | 199/205; 0/24 | 523/524; 0/24 |
| Men, below 60 | 1492/1494; 0/46 | 1103/1117; 0/47 | 1035/1288; 0/47 | 84/86; 0/7 | 243/245; 0/4 |
| Men, 60 to 69 | 2357/2361; 3/91 | 1524/1545; 0/91 | 1717/2019; 0/91 | 207/212; 0/16 | 391/392; 0/12 |
| Men, 70 and older | 2147/2150; 6/95 | 1381/1402; 1/96 | 1528/1819; 0/95 | 169/173; 0/21 | 364/365; 0/15 |
| Women, below 60 | 1450/1459; 1/23 | 846/859; 0/23 | 664/867; 0/23 | 25/25; 0/2 | 123/124; 0/6 |
| Women, 60 to 69 | 1264/1267; 3/41 | 812/833; 0/41 | 643/857; 0/41 | 37/38; 0/1 | 132/133; 0/4 |
| Women, 70 and older | 1184/1187; 2/49 | 764/779; 1/49 | 657/845; 0/49 | 30/32; 0/3 | 159/159; 0/9 |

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
| Pancreatic and biliary | + 1.202 miR-6075 - 0.927 miR-6799-5p - 0.22 miR-125a-3p + 0.711 miR-6836-3p | -8.549 | index of 0 or more |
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

| Model | Cancer hospital, -20 °C route | Outside, -80 °C route |
| --- | --- | --- |
| Oesophagus | 49/568 (8.6%; 6.5 to 11.2%) | 65/4541 (1.4%; 1.1 to 1.8%) |
| Bladder | 24/568 (4.2%; 2.7 to 6.2%) | 291/4541 (6.4%; 5.7 to 7.2%) |
| Liver | 39/568 (6.9%; 4.9 to 9.3%) | 14/4541 (0.3%; 0.2 to 0.5%) |
| Stomach | 26/568 (4.6%; 3.0 to 6.6%) | 222/4541 (4.9%; 4.3 to 5.6%) |
| Glioma | 35/568 (6.2%; 4.3 to 8.5%) | 336/4541 (7.4%; 6.7 to 8.2%) |
| Ovary | 190/568 (33.5%; 29.6 to 37.5%) | 8/4541 (0.2%; 0.1 to 0.3%) |
| Breast 2016 | 477/568 (84.0%; 80.7 to 86.9%) | 933/4541 (20.5%; 19.4 to 21.8%) |

### Single-cancer models on cancers of the two storage routes

| Model | Cancers found, -20 °C route | Cancers found, -80 °C route | Cancer-free called cancer, -80 °C route | AUC, -80 °C route | Sensitivity at 95% specificity, -80 °C route |
| --- | --- | --- | --- | --- | --- |
| Oesophagus | 553/566 (97.7%; 96.1 to 98.8%) | 1/49 (2.0%; 0.1 to 10.9%) | 1/150 (0.7%; 0.0 to 3.7%) | 0.94 (0.90 to 0.97) | 79.6% (32.7 to 89.8%) |
| Liver | 335/348 (96.3%; 93.7 to 98.0%) | 1/52 (1.9%; 0.0 to 10.3%) | 0/150 (0.0%; 0.0 to 2.4%) | 0.90 (0.85 to 0.94) | 63.5% (25.0 to 76.9%) |
| Stomach | 1403/1418 (98.9%; 98.3 to 99.4%) | 0/50 (0.0%; 0.0 to 7.1%) | 91/150 (60.7%; 52.4 to 68.5%) | 0.02 (0.01 to 0.03) | 0.0% (0.0 to 0.0%) |
| Bladder | 377/399 (94.5%; 91.8 to 96.5%) | 1/120 (0.8%; 0.0 to 4.6%) | 0/49 (0.0%; 0.0 to 7.3%) | 0.41 (0.33 to 0.50) | 12.5% (2.5 to 20.8%) |
| Prostate* | 936/1027 (91.1%; 89.2 to 92.8%) | 0/51 (0.0%; 0.0 to 7.0%) | 23/2682 (0.9%; 0.5 to 1.3%) | not known | not known |
| Oesophagus, four pairs* | 552/566 (97.5%; 95.9 to 98.6%) | 0/50 (0.0%; 0.0 to 7.1%) | 0/150 (0.0%; 0.0 to 2.4%) | 0.61 (0.55 to 0.67) | 26.0% (0.0 to 38.0%) |

### GSE73002, samples called cancer by storage route

| Model | Breast cancer, -20 °C | Breast cancer, -80 °C | Benign breast, -20 °C | Prostate cancer (51) or benign prostate disease (42), -80 °C |
| --- | --- | --- | --- | --- |
| miRBiT | 1200/1205 (99.6%; 99.0 to 99.9%) | 0/74 (0.0%; 0.0 to 4.9%) | 54/54 (100.0%; 93.4 to 100.0%) | 0/93 (0.0%; 0.0 to 3.9%) |
| Breast 2016 | 1169/1205 (97.0%; 95.9 to 97.9%) | 64/74 (86.5%; 76.5 to 93.3%) | 49/54 (90.7%; 79.7 to 96.9%) | 10/93 (10.8%; 5.3 to 18.9%) |
| Pair of miRBiT: miR-4258 over miR-4730 | 1188/1205 (98.6%; 97.8 to 99.2%) | 0/74 (0.0%; 0.0 to 4.9%) | 53/54 (98.1%; 90.1 to 100.0%) | 0/93 (0.0%; 0.0 to 3.9%) |
| Pair of miRBiT: miR-663a over miR-1228-5p | 1119/1205 (92.9%; 91.3 to 94.3%) | 0/74 (0.0%; 0.0 to 4.9%) | 47/54 (87.0%; 75.1 to 94.6%) | 0/93 (0.0%; 0.0 to 3.9%) |
| Pair of miRBiT: miR-6787-5p over miR-6800-5p | 1193/1205 (99.0%; 98.3 to 99.5%) | 2/74 (2.7%; 0.3 to 9.4%) | 53/54 (98.1%; 90.1 to 100.0%) | 26/93 (28.0%; 19.1 to 38.2%) |
| Pair of miRBiT: miR-1469 over miR-1268a | 1167/1205 (96.8%; 95.7 to 97.8%) | 0/74 (0.0%; 0.0 to 4.9%) | 52/54 (96.3%; 87.3 to 99.5%) | 0/93 (0.0%; 0.0 to 3.9%) |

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
