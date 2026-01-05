import cmath


def idft(F: list[complex]) -> list[complex]:
    N = len(F)
    W = cmath.exp(2.0 * cmath.pi * 1j / N)
    f: list[complex] = [0j] * N
    for n in range(N):
        for k in range(N):
            f[n] += F[k] * W ** (n * k)
        f[n] /= N

    return f
