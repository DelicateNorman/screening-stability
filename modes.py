"""Exact chord averages without the disk automorphism. Python standard library."""

from fractions import Fraction as Q
from functools import cache
from math import comb


@cache
def avg(a, b, c):
    # E[s^a t^b d^c] for common chord offset d, independent arcsine coordinates s,t.
    if a % 2 or b % 2 or c % 2:
        return Q(0)
    m = (a + b) // 2
    return Q(comb(a, a // 2) * comb(b, b // 2), 4**m) * sum(
        Q((-1) ** i * comb(m, i), 1 + c + 2 * i) for i in range(m + 1)
    )


def chord(n):
    # The difference quotient of (s + i d)^n and (t + i d)^n.
    row = [(k, j - 1 - k, n - j, comb(n, j)) for j in range(1, n + 1) for k in range(j)]
    total = Q(0)
    for a, b, c, p in row:
        for x, y, z, q in row:
            if (c - z) % 2 == 0:
                total += p * q * (-1) ** (((c - z) // 2) % 2) * avg(a + x, b + y, c + z)
    return total


def ellipse(N):
    # P^2+2(1-x)-3/Q^2 >= 0, x=t^2. Multiply by Q^2.
    def mul(a, b):
        return [sum(a[j] * b[k - j] for j in range(k + 1)) for k in range(N + 1)]

    q = [Q(comb(2 * j, j) ** 2, 16**j) for j in range(N + 1)]
    p = [q[j] / (2 * j - 1) ** 2 for j in range(N + 1)]
    a = mul(p, p)
    a[0] += 2
    a[1] -= 2
    out = mul(a, mul(q, q))
    out[0] -= 3
    assert out[:3] == [0, 0, Q(3, 8)] and min(out[2:]) > 0
    print("ellipse product through order", N, ":", out[:4])


if __name__ == "__main__":
    data = [chord(n) for n in range(1, 23)]
    assert data == list(range(1, 23))
    print("22 independent chord norms:", *[int(v) for v in data])
    assert chord(3) != 2
    ellipse(100)
