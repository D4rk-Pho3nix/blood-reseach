# A model of twelve microRNAs published in January 2026 (31 Dec 2026)

Exploratory, and blind: no score, call or accuracy of this model was computed before this file was hashed. Known before: the numbers of samples per label, the results of all other models, the printed results of the source, and that 2,177 of the 2,178 cancer-free samples of its training series occur again in its validation series (count from the sample map).

## Question
A search on 31 December 2026 found a benchmark and model that the earlier searches had missed (10.1097/JS9.0000000000004721). It reports that one fixed threshold works in many validation sets. Its series include GSE73002, whose breast cancers were stored by two routes, but the results are not split. Does the model find the cancers of the -80 °C route?

## Rebuilding
The article names the twelve microRNAs, the method (ridge logistic regression), the training series (GSE137140) and the threshold (0.677). Weights are not printed in the article.
MicroRNAs: miR-1228-5p, miR-1268a, miR-1233-5p, miR-1343-3p, miR-663a, miR-3648, miR-4258, miR-4286, miR-6787-5p, miR-6802-5p, miR-5001-5p, miR-5100.
Training: all lung cancers before surgery against all cancer-free samples of GSE137140, values as deposited, scaled by the mean and standard deviation of the training samples. Penalty with the lowest deviance in ten-fold cross-validation, 20 strengths from 1e-4 to 1e4, seed 0. Cancer if the probability is 0.677 or more.
Choices that the source does not print or leaves unclear: samples after surgery are left out; no further normalisation or batch correction; samples with a blank value in one of the twelve microRNAs are left out.

## Entry condition
Sensitivity and specificity in GSE122497 (printed 1.000 and 0.914) and in GSE73002 (printed 0.895 and 0.983, 1,280 breast cancers and 2,686 cancer-free samples). Passed if all four differ by at most 0.03, the limit of all rebuilt models. One attempt; no setting is changed afterwards.

## Counts
Breast cancers of GSE73002 by route, all and by scan period; GSE59856 and GSE201359 by group; cancers, benign patients and outside controls of GSE211692, also without the chips of GSE137140.

## Reading
If the entry condition fails, the model is listed as failed and nothing is concluded from its counts.
If it passes: an upper 95% limit under one half in the cancers of GSE59856 means that it misses cancers of the other route. A lower limit above one half means that a model that finds cancers of both routes exists, and this is stated in the abstract and the conclusion. Anything between is undecided. The model was found after the list of models was closed and does not enter the count of thirteen models.
