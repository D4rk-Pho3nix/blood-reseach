# The rebuilt model with other random draws (29 Dec 2026)

Exploratory. Prompted by a twelfth critical reading, which came with counts for 200 draws, so the result was known before this file was hashed.

The four-microRNA model was rebuilt from one random draw of the lung dataset (seed 0). The recipe is repeated with seeds 0 to 199, everything else unchanged. For each draw: whether it passes the entry condition of 0.03, and the calls in the cancers and volunteers of GSE59856, in the cancers of GSE211692 without breast cancer and without the chips of GSE137140, in the benign patients and in the outside controls. All draws are reported, also those that fail the entry condition. Samples with a blank value are left out. Seed 0 must give the stored counts.

Reading: if any draw that passes the entry condition finds more than 5% of the cancers of GSE59856, the row of this model gets a range in the figure and the text. Otherwise the missed cancers do not depend on the draw.
