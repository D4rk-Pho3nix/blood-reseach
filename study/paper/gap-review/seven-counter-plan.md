# Counter-tests for the model trained on seven cancer types (29 Dec 2026)

Exploratory. Prompted by a critical reading, which came with counts for all three parts (77 of 139 liver disease patients, 0 of 180 samples after surgery, 2 of 400 cancers after a rough mapping), so the results were known in this form before this file was hashed.

The model rebuilt from [p811] gets the tests that every other late model had, with the same groups, scores and limits. The model is that of seed 0.

1. GSE113740: liver disease patients of Osaka, stored at -80 °C, called cancer.
2. GSE137140: samples before and after lung cancer surgery called cancer. The samples before surgery include chips of the draw.
3. The value distribution of GSE59856 imposed on GSE211692 and the reverse. If the lower limit of the cancers found in GSE59856 after mapping lies above one half, the value distribution explains the missed cancers of this model.

All results are printed, those against a reading by route as well.
