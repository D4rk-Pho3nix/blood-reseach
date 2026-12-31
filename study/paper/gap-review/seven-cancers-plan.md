# A fourth model for several cancers, trained on seven cancer types (29 Dec 2026)

Exploratory, and blind: no score, call or accuracy of this model was computed before this file was hashed. Known before: the numbers of samples per label, the number of blank values, and the results of the rebuilt model of [p804], which shares one of its four microRNAs (miR-5100).

## Question
The paper states that every model for several cancers that it tested misses most cancers of the -80 °C route. One published model of the same kind was not tested [p811]. It is the weighted sum of miR-5100, miR-1228-5p, miR-8073 and miR-663a, with the t statistics of its training samples as weights, scaled to 0 to 10, cancer at 5.3 or more. The weights are not printed. Does it follow the pattern?

## Rebuilding
Samples: the eight source datasets, one record per chip, in the order of the source: set 1 lung (GSE137140, without samples after surgery), set 2 ovary, liver, bladder (GSE106817, GSE113740, GSE113486), set 3 oesophagus, stomach, prostate, glioma (GSE122497, GSE164174, GSE112264, GSE139031). A chip belongs to the first dataset that holds it. This gives the printed numbers of lung, bladder, liver, breast, colorectal, oesophageal, stomach, pancreatic, biliary and prostate cancers.
Cancers of the draw, as printed: 208 lung from set 1; 200 each of ovary, liver and bladder from set 2; 200 each of oesophagus, stomach and prostate from set 3.
Controls of the draw: 1,408. The printed totals less the printed validation numbers give 677 from set 1, 131 from set 2 and 600 from set 3.
Choices that the source does not print: controls are drawn at random and not matched by age and sex; the scale uses the lowest and highest weighted sum of the draw; samples with a blank value in one of the four microRNAs are left out. Seed 0 is the model; seeds 0 to 199 show the influence of the draw.

## Entry condition
On the samples outside the draw: the sensitivity over the cancer types printed for each validation set, without breast cancer (printed 1%), against the printed values weighted by our numbers of samples; the specificity against the printed 1.00, 0.99 and 0.98 weighted in the same way. Passed if both differ by at most 0.03, as for all models.

## Counts
GSE211692 without the chips of the draw, and without all chips of the eight datasets; benign patients; outside controls; GSE59856 and GSE201359 by group; breast cancers of GSE73002 in both routes; scan months.

## Reading
If the entry condition fails, the model is listed as failed and nothing else is concluded.
If it passes: an upper 95% limit under one half in the cancers of GSE59856, with a lower limit above one half in the cancers of GSE211692 without breast cancer, means that it misses cancers of the other route, and the statement holds for four models. A lower limit above one half in GSE59856 means that the statement is wrong and is withdrawn wherever it stands. Then the calls in the volunteers of GSE59856 and in benign patients decide whether the model separates cancer or calls most samples cancer. Anything between is reported as undecided.
