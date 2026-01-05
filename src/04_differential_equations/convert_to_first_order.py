from typing import Callable

import numpy as np


def make_system(F: Callable[..., float], order: int) -> Callable[[float, np.ndarray], np.ndarray]:
    def system(t: float, x: np.ndarray) -> np.ndarray:
        dxdt = np.zeros(order)
        for i in range(order - 1):
            dxdt[i] = x[i + 1]
        dxdt[order - 1] = F(t, *x)
        return dxdt
    return system
