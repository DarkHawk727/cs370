import numpy as np
from numpy.polynomial import polynomial as P


def lagrange_solve(xs: np.ndarray, ys: np.ndarray) -> P.Polynomial:
    p = P.Polynomial([0])
    for k in range(xs.shape[0]):
        num: P.Polynomial = P.Polynomial([1])
        temp = P.Polynomial([0, 1])
        denom = 1.0
        for x in np.concatenate((xs[:k], xs[k + 1 :])):
            num *= temp - x
            denom *= xs[k] - x
        p += ys[k] * num / denom

    return p
