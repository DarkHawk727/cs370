import cmath


def dft(f: list[float]) -> list[complex]:
    N = len(f)
    W = cmath.exp(2.0 * cmath.pi * 1j / N)
    F: list[complex] = [0j] * N
    for k in range(N):
        for n in range(N):
            F[k] += f[n] * W ** (-n * k)
        F[k] /= N

    return F
