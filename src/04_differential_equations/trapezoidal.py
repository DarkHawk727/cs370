from typing import Callable, List


def trapezoidal_rule(
    y_0: float,
    ts: List[float],
    f: Callable[[float, float], float],
    tol: float = 1e-6,
    max_iter: int = 100,
) -> List[float]:
    ys = [y_0]
    N = len(ts)

    for n in range(N - 1):
        h = ts[n + 1] - ts[n]

        # Since the method is implicit, we use fixed-point iteration to solve for y_next
        y_guess = ys[n] + h * f(ts[n], ys[n])
        for _ in range(max_iter):
            y_next = ys[n] + (h / 2) * (f(ts[n], ys[n]) + f(ts[n + 1], y_guess))
            if abs(y_next - y_guess) < tol:
                break
            y_guess = y_next

        ys.append(y_next)

    return ys
