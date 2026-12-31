# Missing cells for the two models added last (29 Dec 2026)

Exploratory. The model for thirteen cancer types and the four pairs for oesophageal cancer were run on fewer groups than the earlier rules. This plan fills the same cells for both, so that one table can show all rules. The main counts of both models were known when this file was hashed; the counts asked for here were not.

1. Own cancers in GSE211692 that are not in the dataset or datasets that built the model. For the model for thirteen cancer types: all cancers.
2. The 93 samples of GSE73002 labelled prostate disease.
3. The four pairs in GSE201359 and in the breast cancers of GSE73002 in September 2014, May 2015 and on 8 May 2015.
4. The model for thirteen cancer types by scan month in GSE211692: same procedure as for the other models, months with 20 or more samples, building samples removed.
5. Number of breast cancers of GSE73002, in all and in September 2014, that are in the datasets that built each model.

Reading of 4: a group that differs by more than 50 points between two months means that scan period stays open for this model; if every group stays within 20 points the model is called stable, as miRBiT was.
