import numpy as np
from numpy.polynomial import polynomial as P


def vandermonde_solve(xs: np.ndarray, ys: np.ndarray) -> P.Polynomial:
    V = np.vander(xs, increasing=True)
    coefficients = np.linalg.solve(V, ys)

    return P.Polynomial(coefficients)
