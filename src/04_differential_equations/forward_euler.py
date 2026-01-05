from typing import Callable, List


def forward_euler(y_0: float, ts: List[float], f: Callable[[float, float], float]) -> List[float]:
    ys = [y_0]
    N = len(ts)

    for n in range(N - 1):
        h = ts[n + 1] - ts[n]

        y_next = ys[n] + h * f(ts[n], ys[n])

        ys.append(y_next)

    return ys
