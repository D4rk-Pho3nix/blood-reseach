# Serum after surgery, and all indices in the second dataset stored at -80 C (28 Dec 2026)

Exploratory. Prompted by a third critical reading that came with rough counts. For three models (miRBiT 180 of 180, lung index 0 of 180, rebuilt four-microRNA model 0 of 180) the calls after surgery were already in `results-secondary/audit.json` since the first day and had not been reported in the paper. The other results were known from rough counts when this file was hashed.

## A. Before and after lung cancer surgery (GSE137140, -20 C route)
Every index and miRBiT on the 1,566 samples taken before surgery and the 180 taken after it. Calls, median index, chip slides shared by the two groups, overlap with GSE211692.
Reading: calls that do not fall after surgery do not follow the tumour. No calls after surgery: the -20 C route alone does not produce a cancer call by that index; a tumour signal or a scan period remain possible.
Limits fixed before the run: samples after surgery lie on their own slides, the records hold no scan date, and pairs of one patient cannot be matched.

## B. Every index on GSE201359 (-80 C route)
Cancers, healthy volunteers and patients in hospital for diabetes education. Samples left out because of blank values are counted. Separate from the locked test of this dataset, which stays as it is.
Reading: descriptive. False alarms that differ strongly from those in the volunteers of GSE59856 show that the -80 C route is not one condition for that index.

## C. Months of the own cancers in the external tests
Pancreatic and biliary cancers of GSE211692 by scan month for the pancreatic and biliary index, months with at least 20 samples. Cancers of GSE201359 by scan month for the bladder index, and its calls in other cancer types of the -20 C route in the years 2017 and 2018.
Reading: if every month lies below 50%, the failure is not limited to one scan period of the tested route.
