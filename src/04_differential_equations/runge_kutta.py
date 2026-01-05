from typing import Callable, List


def midpoint_runge_kutta(y_0: float, ts: List[float], f: Callable[[float, float], float]) -> List[float]:
    ys = [y_0]
    N = len(ts)

    for n in range(N - 1):
        h = ts[n+1] - ts[n]

        k_1 = h * f(ts[n], ys[n])
        k_2 = h * f(ts[n] + h, ys[n] + k_1)
        y_next = ys[n] + (k_1 + k_2) / 2

        ys.append(y_next)

    return ys


def runge_kutta_4(y_0: float, ts: List[float], f: Callable[[float, float], float]) -> List[float]:
    ys = [y_0]
    N = len(ts)

    for n in range(N - 1):
        h = ts[n + 1] - ts[n]

        k_1 = h * f(ts[n], ys[n])
        k_2 = h * f(ts[n] + (h / 2), ys[n] + (k_1 / 2))
        k_3 = h * f(ts[n] + (h / 2), ys[n] + (k_2 / 2))
        k_4 = h * f(ts[n] + h, ys[n] + k_3)
        y_next = ys[n] + (k_1 / 6) + (k_2 / 3) + (k_3 / 3) + (k_4 / 6)

        ys.append(y_next)

    return ys


def runge_kutta_fehlberg(y_0: float, ts: List[float], f: Callable[[float, float], float]) -> List[float]:
    ys = [y_0]
    N = len(ts)

    for n in range(N - 1):
        h = ts[n + 1] - ts[n]

        k_1 = h * f(ts[n], ys[n])
        k_2 = h * f(ts[n] + h / 4, ys[n] + k_1 / 4)
        k_3 = h * f(ts[n] + 3 * h / 8, ys[n] + 3 * k_1 / 32 + 9 * k_2 / 32)
        k_4 = h * f(ts[n] + 12 * h / 13, ys[n] + 1932 * k_1 / 2197 - 7200 * k_2 / 2197 + 7296 * k_3 / 2197)
        k_5 = h * f(ts[n] + h, ys[n] + 439 * k_1 / 216 - 8 * k_2 + 3680 * k_3 / 513 - 845 * k_4 / 4104)
        k_6 = h * f(ts[n] + h / 2, ys[n] - 8 * k_1 / 27 + 2 * k_2 - 3544 * k_3 / 2565 + 1859 * k_4 / 4104 - 11 * k_5 / 40)
        y_next_star = ys[n] + 25 * k_1 / 216 + 1408 * k_3 / 2565 + 2197 * k_4 / 4104 - k_5 / 5
        y_next = ys[n] + 16 * k_3 / 135 + 6656 * k_3 / 12825 + 28561 * k_4 / 56430 - 9 * k_5 / 50 + 2 * k_6 / 55

        ys.append(y_next)

    return ys
