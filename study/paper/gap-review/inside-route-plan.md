# Ranking of the multi-cancer models inside one storage route (29 Dec 2026)

Exploratory. Prompted by a fifteenth critical reading, which came with rough counts for test 1, so those were known before this file was hashed. The results of test 2 were not known.

Question: inside one storage route, does the score of a model rank cancers above people without cancer?

Scores. miRBiT: the number of its four votes, 0 to 4, and no result if one of the eight microRNAs is blank. Model for 13 cancer types and rebuilt four-microRNA model: their weighted sums.

1. Route of -20 °C, GSE211692. Cancers against benign patients of the cancer hospital, over all months and in each scan month with 20 or more samples on both sides. Cancers against outside controls of the other route for comparison. For the rebuilt model breast cancers and all chips of its own dataset are left out.
2. Route of -80 °C, miRBiT only. GSE59856: cancers against volunteers and against benign patients, and inside each slide series as in the check of slide series. GSE201359: cancers against controls.

Bootstrap intervals as before. The number of samples with each number of votes is printed.

Limits fixed in advance. All benign patients of GSE211692 and most cancers trained miRBiT, which favours it. The benign patients have three types of disease and may differ from people without any disease. An AUC near 0.5 in test 1 means that no number of votes separates the groups. An AUC clearly above 0.5 in most months means that some information on cancer remains, and the text on a shortcut gets that limit.
