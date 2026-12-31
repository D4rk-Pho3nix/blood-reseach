# A printed model for thirteen cancer types (29 Dec 2026)

Exploratory in the sense that it was added late, but blind: no score or count of this model had been computed or seen when this file was hashed. Only sample numbers were counted. The model was found by searching the full text of every collected paper that uses this data collection for a printed formula or cut-off.

## Model, as printed
0.0005032411 miR-663a + 0.0006917428 miR-6802-5p + 0.0072807475 miR-8073 - 0.0194274974 miR-3184-5p - 1.1271024323. Logistic regression, built on cancers of the four series GSE106817, GSE112264, GSE113486 and GSE113740 against cancer-free samples. Printed for the validation part: sensitivity 0.9773, specificity 0.9413, AUC 0.9815.
Two details are not printed and are fixed here:
- Cut-off: 0 on this scale, a probability of 0.5.
- Scale: signal, not its logarithm, so 2 to the power of the public value. On the logarithmic scale, where values stay below 20, the positive terms cannot reach the constant and the model would never call cancer.
The authors normalised the four series together by quantiles. We use the public values, which are already normalised. The entry condition decides whether that is close enough.

## Entry condition
As for the single-cancer indices: sensitivity and specificity within 0.05 of the printed validation values. Cancers: distinct chips with a cancer label in the four series (3,350; printed 3,352). Cancer-free: distinct chips labelled non-cancer in GSE106817, GSE112264 and GSE113486; samples with hepatitis, cirrhosis or a negative biopsy are not used. If the model fails, it is listed as failed and its counts below carry no conclusion. No other scale or cut-off will be tried.

## Tests
Samples with a blank value are left out and counted.
A. GSE59856 by diagnosis and GSE201359 by group (-80 C route).
B. Breast cancers of both routes in GSE73002: all months, September 2014, May 2015.
C. GSE211692: cancers by type, benign patients of the cancer hospital, outside controls.
D. Equal calls on chips under both array releases, limit 95%.
E. AUC of the cancers of GSE59856 against its volunteers and its benign patients.

## Reading
The model misses cancers of the other route if the upper 95% limit is under one half in the 400 cancers of GSE59856. It holds if the lower limit is above one half there and fewer than half of the volunteers are called. It follows the route if in GSE73002 the difference between routes is above 50 points, or if more than half of the benign patients of the cancer hospital and less than 10% of the outside controls are called. Whatever the result, it is reported with the same weight as the other models.
