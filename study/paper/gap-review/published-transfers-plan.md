# The microRNAs of two published models that transferred (29 Dec 2026)

Exploratory. Prompted by a critical reading, which came with rough values for all six microRNAs, so the direction of the results was known before this file was hashed.

## Question
Two studies report a high AUC on cancers of the -80 °C route for models built on -20 °C cancers: a pancreatic model in GSE59856 [p001] (miR-125b-1-3p, miR-4648, miR-3201) and a breast panel in GSE73002 [p799] (miR-23b-3p, miR-92a-3p, miR-191-5p). Do these microRNAs separate cancer from people without cancer inside both routes?

## Counts
AUC of each microRNA, cancer against cancer-free, with bootstrap interval; above 0.5 means higher in cancer.
Pancreatic: GSE59856 against volunteers, whole and inside each slide series with 5 or more samples on both sides; GSE211692 against benign patients of the cancer hospital and against outside controls.
Breast: GSE73002, 74 cancers of the -80 °C route against people without cancer of that route; cancers of the -20 °C route against benign breast disease; GSE211692 against benign patients and against outside controls.

## Reading
A microRNA carries cancer information in both routes if its AUC lies on the same side of 0.5 in both, with intervals that exclude 0.5, against people of the same route, by at least 0.1. If one does, the paper names it as evidence for a signal that transfers. If none does, the published values are separations inside the -80 °C data that do not return against benign patients of the -20 °C route. Benign patients are harder to separate than volunteers, so a missing separation is no proof that the microRNA carries nothing.
