# Rival explanations and missing opposites (28 Dec 2026)

Exploratory. Prompted by a critical reading of the draft. That reading came with rough counts for most parts, so the direction of most results was known before this file was hashed. The file fixes groups, measures and how each outcome is read. All formulas and cut-offs stay unchanged. Benign patients of the cancer hospital are the 568 linked samples of GSE211692 used before.

## A. Does the breast index detect cancer in the -20 C route?
GSE211692: share called cancer by diagnosis, benign patients by sex; AUC of breast cancer against the benign patients, all, women, and those with breast or ovary disease.
Reading: lower limit of the AUC against all benign patients above 0.9: it separates cancer in this route. Upper limit below 0.8: high sensitivity there is not evidence of detection, and the text must say so.

## B. Array release
GSE59856 and GSE73002 were deposited under release 20 of the array (GPL18941), the other series under release 21 (GPL21263). Chips deposited in both GSE73002 and GSE211692 are scored in both copies by every index and miRBiT: equal calls and median shift of the index.
Reading: at least 95% equal calls: annotation and processing of the release do not explain a loss of nearly all cancers for that index. This does not test a different print run of slides.

## C. Scan period inside one route
Calls by scan year in GSE211692 for miRBiT (cancers, benign patients, linked outside controls), and by scan month for the own cancers of the four indices. Months with at least 5 samples are listed. For GSE73002, miRBiT by month in the cancers it was not trained on.
Reading: at least 80% of the -20 C cancers found in every month with 20 or more samples: ordinary scan periods do not produce a loss of nearly all cancers.

## D. Ranking in the reverse test
AUC and sensitivity at 95% specificity of the pancreatic and biliary index in the -20 C route, against the benign patients and against outside controls, and in its own data against healthy volunteers.
Reading: AUC interval wholly below that in the own data: ranking is lost as well as the threshold. The comparison groups differ, benign patients against healthy volunteers.

## E. Other cancer types and ranking inside the -20 C route
Every index with a printed formula on the six cancer types present in GSE211692 and GSE59856. Every pair is printed, also those against the pattern. Types used to build an index are marked in the text. AUC of oesophagus, liver, stomach and bladder against the benign patients inside the -20 C route.
Reading: descriptive. A call in another cancer type is not an error of detection for every index.

## F. Transfer of the saved training models to GSE59856
The three saved models of the external test, both cut-offs, no refitting. Blank values are set to 0.1 as before. A microRNA absent from the release gets the training mean. Repeated with the value distribution of GSE211692.
Reading: lower limit of sensitivity above 50% and upper limit of false alarms in volunteers below 50%: transfer. Upper limit of sensitivity below 50%: no transfer. AUC is given, with the warning that no slide holds both groups.

## G. Haemolysis marker in the main comparisons
miR-451a minus miR-23a-3p. For oesophagus, liver, stomach and the pancreatic and biliary index: samples between the larger 5th and the smaller 95th percentile of both routes, share found by route. GSE201359 is left out if the marker is blank in more than a third of its cancers.
Reading: the difference between routes keeps an interval above 50 points (25 points for the reverse test): the marker level does not explain it.

## H. Side models of the training experiment
No new run. Balanced accuracy of the finished side models and controls is tabulated for all three arms, with the best possible cut-off on the test labels.

## I. Stage
Own cancers of the stomach and liver indices by stage in GSE211692.
