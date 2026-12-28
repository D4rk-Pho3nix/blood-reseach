# Reverse test, haemolysis marker, age and sex, gap between routes (28 Dec 2026)

Exploratory. Prompted by an external reader. A rough version of every part had been computed before this file was hashed, so its results were known. The file fixes the rules; it is not evidence of a prediction.

## A. Reverse test: an index built on -80 C samples, applied to the -20 C route
Model: the four-microRNA index for pancreatic and biliary tract cancer of the 2015 study (GSE59856), the one its authors chose and tabulated: 1.202 miR-6075 - 0.927 miR-6799-5p - 0.220 miR-125a-3p + 0.711 miR-6836-3p - 8.549, cancer if the index is 0 or more.
1. Entry condition: the printed counts of its Table 4 in every group of GSE59856, exactly.
2. Main result: pancreatic and biliary tract cancers of GSE211692 (-20 C route) called cancer, exact 95% intervals. Mark as before: the index misses cancers of a route if the interval lies wholly below 50%.
3. Also counted: cancer-free samples of the cancer hospital and outside controls, stage, and the same samples with the mean value distribution of GSE59856.
4. The study prints 13 formulas with 1 to 10 microRNAs. All are applied, and the range is reported.

## B. Haemolysis marker in GSE73002 (one hospital, two routes)
Marker: miR-451a minus miR-23a-3p, log2, within a sample. Published limits are for PCR, so no sample is labelled haemolysed.
1. Median by route in breast cancers.
2. Overlap: from the larger of the two 5th percentiles to the smaller of the two 95th percentiles. miRBiT calls inside the overlap by route. The same with the full range of both routes.
Reading: if cancers of the -20 C route inside the overlap are still called and those of the -80 C route are not, the marker level alone does not explain the calls.

## C. Age and sex
Indices for oesophagus, liver, stomach and bladder. Age and sex as deposited in GEO. Groups: men and women; below 60, 60 to 69, 70 and older. Counts are given for every group, also small ones. GSE201359 has neither, and GSE59856 has no age for liver cancers.

## D. Gap between routes
Difference of the two sensitivities with Newcombe's interval without continuity correction, for the four indices, the reverse test and miRBiT in GSE73002.

## E. Stomach index
Mean signal in stomach cancers of GSE59856 minus that of GSE211692, times the weight, for each microRNA.
