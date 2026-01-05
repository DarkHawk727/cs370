import numpy as np
from typing import Literal

BoundaryCondition = Literal["natural", "clamped", "free"] | Literal["clamped"] | Literal["free"]

def cubic_spline(xs: np.ndarray, ys: np.ndarray, boundary_conditions: BoundaryCondition):
    pass