import numpy as np
from scipy.stats import rankdata

import training


class Transformed:
    def __init__(self, transform, model):
        self.transform, self.model = transform, model

    def predict_proba(self, x):
        return self.model.predict_proba(self.transform(x))


def within_sample_ranks(x):
    return ((rankdata(x, axis=1) - 1) / (x.shape[1] - 1)).astype(np.float32)


def quantile_map(train):
    reference = np.sort(train, axis=1).mean(0)
    positions = np.linspace(0, 1, len(reference))
    return lambda x: np.interp(within_sample_ranks(x), positions, reference).astype(np.float32)


def fit_transformed(transform, x, cancer, from_hospital):
    return Transformed(transform, training.fit_primary(transform(x), cancer, from_hospital))
