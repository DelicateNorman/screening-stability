"""Floating search on ellipses. No rigorous bounds."""

import numpy as np
from scipy.special import ellipe, eval_jacobi
from numpy.polynomial.legendre import leggauss


def basis(z, degree):
    r = 2 * abs(z) ** 2 - 1
    return np.column_stack(
        [
            (z ** (2 * j)).real * eval_jacobi(m - j, -0.5, 2 * j, r)
            for m in range(degree + 1)
            for j in range(m + 1)
        ]
    )


def grid(n, degree):
    t, w = leggauss(n)
    t = (1 + t) / 2
    w = w / 2
    theta = np.pi * t / 2
    h = np.pi * (t - 0.5)
    a = np.pi * t
    b = a[:, None] * t[None, :]
    mass = np.pi / 2 * w * np.cos(h)
    triangle = 2 * t[:, None] * w[:, None] * w[None, :]
    rho = np.cos(h[:, None, None])
    off = 1j * np.sin(h[:, None, None])
    x = rho * np.cos(a[None, :, None]) + off
    y = rho * np.cos(b[None, :, :]) + off
    base = (mass[:, None, None] * triangle).ravel()
    assert abs(base.sum() - 1) < 1e-12
    data = []
    for p, v in zip(theta, w):
        rot = np.exp(1j * p)
        A = basis((x * rot + np.zeros_like(y)).ravel(), degree)
        B = basis((y * rot).ravel(), degree)
        data.append((A, B, v, p))
    return base, abs(x - y).ravel(), data


def evaluate(mesh, t, ks):
    weights, d, rows = mesh
    radius = 2 * (1 + t) * ellipe(4 * t / (1 + t) ** 2) / np.pi
    delta = np.pi * (1 - (1 - t * t) / radius**2)
    D = rows[0][0].shape[1]
    S = np.zeros((len(ks), D, D))
    H = np.zeros_like(S)
    for A, B, v, p in rows:
        L = abs(1 + t * np.exp(2j * p)) / radius
        dist = d * L
        for i, k in enumerate(ks):
            wt = weights * np.exp(-k * dist) * (v / L)
            S[i] += A.T @ (B * wt[:, None])
            H[i] += A.T @ (B * (wt * dist)[:, None])
    values = []
    for U, V in zip(S, H):
        sol = np.linalg.solve((U + U.T) / 2, np.eye(D)[0])
        values.append(8 * sol @ V @ sol)
    return np.array(values), delta


def run(n, degree):
    mesh = grid(n, degree)
    ks = (0, 0.1, 0.5, 1, 2, 4, 8)
    disk, _ = evaluate(mesh, 0, ks)
    assert abs(disk[0] - 16 / np.pi) < 1e-7
    print("order", n, "degree", degree, "screening", ks, flush=True)
    for t in (0.08, 0.2, 0.4, 0.6, 0.8):
        ell, delta = evaluate(mesh, t, ks)
        print(t, np.round((disk - ell) / delta, 7), flush=True)


if __name__ == "__main__":
    run(16, 3)
    run(24, 5)
