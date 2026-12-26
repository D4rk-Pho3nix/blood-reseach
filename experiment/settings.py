from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "study"
PAPER = AUDIT / "paper"
VERIFICATION = AUDIT / "verification"
RESULTS = PAPER / "results"
SECONDARY = PAPER / "results-secondary"
UNITS = PAPER / "units"
DATA = ROOT / "data"
SOURCES = ROOT / "experiment/data-sources.json"

SEEDS = tuple(range(20))
MEMORY_LIMIT_GB = 6.0

LINK_THRESHOLD = 0.97
LINK_TEST_SETS = ("GSE106817", "GSE113740", "GSE113486", "GSE139031", "GSE211692")
OPENED_SETS = ("GSE112264", "GSE122497", "GSE137140", "GSE164174")

HELD_OUT = ("prostate", "bone_soft_tissue", "breast_ovary")
ARMS = {"mixed_controls": 0.5, "outside_only": 0.0, "hospital_only": 1.0}
TRAIN_CONTROLS = 280
TRAIN_CANCERS = 1000
TEST_CANCERS = 2000
TEST_OUTSIDE = 1000

PRIMARY_C = 1.0
PRIMARY_MAX_ITER = 5000
DECISION_THRESHOLD = 0.5
BOOTSTRAPS = 2000
PERMUTATIONS = 10000
CONTROL_SHARES = (0.10, 0.25, 0.50, 0.75)
TOP_MIRNAS = 211
MIN_MEAN_LOG2 = 5.0

DEVELOPMENT_SETS = ("GSE106817", "GSE112264", "GSE113486", "GSE113740", "GSE122497", "GSE124158-GPL18941",
                    "GSE124158-GPL21263", "GSE137140", "GSE139031", "GSE164174")
WITHOUT_CODES = ("GSE120584", "GSE150693")
EXPRESSION_SETS = (*DEVELOPMENT_SETS, *WITHOUT_CODES, "GSE211692")

GATE = 0.03
SURGERY = "Lung cancer, post-operation"
RECONSTRUCTIONS = {
    "p804": {
        "name": "p804 4-microRNA model (reconstruction)",
        "seed": 0, "cancers": 208, "controls_per_hospital": 104, "cut": 6.0,
        "mirnas": ("hsa-miR-5100", "hsa-miR-1343-3p", "hsa-miR-1290", "hsa-miR-4787-3p"),
        "unprinted_choices": (
            "discovery samples: random draw (seed 0) of 208 pre-operation lung cancers, 104 cancer-hospital and 104 Yokohama controls of GSE137140",
            "weights: equal-variance two-sample t statistics, cancer minus control, in that draw",
            "scaling to 0-10: by the lowest and highest weighted sum in that draw, not clipped outside it",
            "an index of exactly 6 counts as cancer"),
    },
    "p008": {
        "name": "CR-miRNA signature (reconstruction)",
        "seed": 0, "cut": 0.5, "lasso_folds": 5, "lasso_alphas": 50, "rfe_keep": 306, "rfe_step": 0.2, "rfe_trees": 200,
        "svm_c": 1.0, "ada_rounds": 150, "ada_depth": 3, "stack_folds": 10, "gbm_trees": 100, "gbm_depth": 2,
        "unprinted_choices": (
            "GSE113468 in the text is read as GSE113486",
            "development samples: one record per chip code (lowest-numbered dataset), cancer or cancer-free by every label, without after-surgery and exosome/serum samples",
            "missing values: replaced by the mean of the probe in the same dataset, then by the overall mean",
            "ComBat without covariates; GSE211692 is adjusted as its own batch towards the development sets, without its labels",
            "LASSO: linear, 5-fold cross-validated penalty at minimum error; recursive elimination: random forest importance down to the printed 306 microRNAs",
            "support vector: radial kernel, C = 1, gamma 'scale'; AdaBoost: 150 trees of depth 3; neither is tuned",
            "gradient boosting: 100 trees of depth 2 on 10-fold out-of-fold outputs of the two models",
            "all 24 mixed brain records of GSE211692 count as non-cancer, as in the 6,269 controls of the miRBiT list"),
    },
}

AUDIT_SETS = tuple(s for s in (*DEVELOPMENT_SETS, "GSE211692") if not s.startswith("GSE124158"))

FOREST_TREES = 500
DRO_STEP = 0.005
DRO_GROUP_STEP = 0.01
DRO_ITERATIONS = 2000
SHUFFLE_RANGE = (0.45, 0.55)
THREADS = 6

PRIMARY_THREADS = 12
SECONDARY_THREADS = 3
CHECK_TOLERANCE = 1e-8

FINAL_SEED = 0
UNDETECTED_LOG2 = 0.1
HIGHEST_LOG2 = 25.0
