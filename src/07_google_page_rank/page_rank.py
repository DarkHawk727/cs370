import numpy as np


def page_rank(G: np.ndarray, alpha: float = 0.85) -> np.ndarray:
    R = G.shape[0]

    degs = np.sum(G, axis=0)
    dangling = degs == 0

    degs_safe = degs.copy()
    degs_safe[dangling] = 1.0
    P = G / degs_safe

    e = np.ones((R, 1))

    d = dangling.astype(float).reshape((R, 1))

    M = alpha * (P + 1.0 / R * e * d.T) + (1.0 - alpha) / R * e * e.T

    p = np.full((R, 1), 1.0 / R)
    while True:
        p_next = M @ p
        if np.linalg.norm(p_next - p, "fro") <= 1e-8:
            break
        p = p_next

    return p
