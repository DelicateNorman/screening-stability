"""Test the sharp screened derivative deficit. Adapted from our plate checker (see README)."""

import json
from fractions import Fraction as Q
from pathlib import Path
from flint import arb, ctx


def require(condition):
    if not condition:
        raise ValueError("invalid certificate or unresolved strict comparison")


def number(x):
    require(type(x) is str)
    return Q(x)


def real(q):
    return arb(q.numerator) / q.denominator


def det(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def corners(rect):
    return [(x, y) for x in rect[:2] for y in rect[2:]]


def dist2(box, other, far):
    ans = Q(0)
    for i in (0, 2):
        a, b = box[i : i + 2]
        c, d = other[i : i + 2]
        delta = max(b - c, d - a) if far else max(Q(0), a - d, c - b)
        ans += delta**2
    return ans


def primitive(a, b):
    if not a or not b:
        return arb(0)
    x, y = real(a), real(b)
    return x * (y / abs(x)).asinh() + y * (x / abs(y)).asinh()


def average(rect, x, y):
    a, b, c, d = rect
    return (
        primitive(b - x, d - y)
        - primitive(b - x, c - y)
        - primitive(a - x, d - y)
        + primitive(a - x, c - y)
    ) / real((b - a) * (d - c))


def samples(box, rect, far):
    point = []
    for i in (0, 2):
        mid = (rect[i] + rect[i + 1]) / 2
        left, h = box[i : i + 2]
        if far:
            point.append(left if abs(left - mid) > abs(h - mid) else h)
        else:
            point.append(min(h, max(left, mid)))
    return point


def cells(bounds, n):
    left, h, c, d = bounds
    a, b = (h - left) / n, (d - c) / n
    for i in range(n):
        for j in range(n):
            yield left + i * a, left + (i + 1) * a, c + j * b, c + (j + 1) * b


def test(tiles, boxes, k):
    vmin = vmax = None
    for box in boxes:
        lo = hi = arb(0)
        for rect, mass in tiles:
            near = real(dist2(box, rect, False)).sqrt()
            far = real(dist2(box, rect, True)).sqrt()
            a = average(rect, *samples(box, rect, True))
            b = average(rect, *samples(box, rect, False))
            lo += mass * (a * (-k * far).exp()).max(a - k)
            hi += mass * (b * (-k * near).exp()).min(b - k * (-k * far).exp())
        vmin = lo if vmin is None else vmin.min(lo)
        vmax = hi if vmax is None else vmax.max(hi)
    require(vmin is not None and vmin > 0 and vmax > 0)
    low = high = arb(0)
    for box, m1 in tiles:
        for rect, m2 in tiles:
            low += m1 * m2 * (-k * real(dist2(box, rect, True)).sqrt()).exp()
            high += m1 * m2 * (-k * real(dist2(box, rect, False)).sqrt()).exp()
    return 4 * arb.pi() * low / vmax**2, 4 * arb.pi() * high / vmin**2


def charges(rows, inside):
    require(type(rows) is list and len(rows) > 0)
    output = []
    for row in rows:
        require(type(row) is list and len(row) == 5)
        a, b, c, d, w = map(number, row)
        require(a < b and c < d and w > 0)
        rect = a, b, c, d
        require(all(inside(p) for p in corners(rect)))
        output.append((rect, real(w)))
    return output


def bounds(data):
    require(set(data) == {"k", "vertices", "disk", "plate", "mesh", "bits"})
    n = data["mesh"]
    require(
        type(n) is int and n >= 1 and type(data["bits"]) is int and data["bits"] >= 32
    )
    with ctx.workprec(data["bits"]):
        k = real(number(data["k"]))
        require(k > 0)
        raw = data["vertices"]
        require(type(raw) is list and len(raw) >= 3)
        require(all(type(p) is list and len(p) == 2 for p in raw))
        pts = [tuple(map(number, p)) for p in raw]
        require(len(set(pts)) == len(pts))
        edges = list(zip(pts, pts[1:] + pts[:1]))
        for a, b in edges:
            require(all(det(a, b, p) > 0 for p in pts if p not in (a, b)))
        per = sum(real((x - u) ** 2 + (y - v) ** 2).sqrt() for (x, y), (u, v) in edges)
        R = per / (2 * arb.pi())
        origin = (Q(0),) * 4
        # Exterior disk charges are allowed for the upper bound ONLY.
        rects = charges(data["disk"], lambda p: True)
        interior = all(
            real(p[0] ** 2 + p[1] ** 2) < R**2
            for rect, _ in rects
            for p in corners(rect)
        )
        # Rational box containing the disk. P/6 is larger than the radius.
        r = sum(abs(x - u) + abs(y - v) for (x, y), (u, v) in edges) / 6
        scan = (
            b
            for b in cells((-r, r, -r, r), n)
            if not real(dist2(b, origin, False)) > R**2
        )
        dl, du = test(rects, scan, k)
        if not interior:
            dl = arb(0)
        rects = charges(
            data["plate"], lambda p: all(det(a, b, p) >= 0 for a, b in edges)
        )
        X, Y = zip(*pts)
        scan = (
            s
            for s in cells((min(X), max(X), min(Y), max(Y)), n)
            if all(max(det(a, b, p) for p in corners(s)) >= 0 for a, b in edges)
        )
        pl, pu = test(rects, scan, k)
        area = sum(x * v - y * u for (x, y), (u, v) in edges) / 2
        delta = arb.pi() - real(area) / R**2
        require(delta > 0)
        target = 32 * delta / (3 * arb.pi() ** 2)
        # Unit disk Coulomb capacity 8 and diameter 2.
        disk_floor = 16 / arb.pi() * (-2 * k * R).exp()
        return (
            k * R,
            (dl / R**2).max(disk_floor) - pu / R**2 - target,
            (du - pl) / R**2 - target,
        )


def refutes(data):
    return bool(bounds(data)[2] < 0)


if __name__ == "__main__":
    import sys

    data = json.loads(
        Path(sys.argv[1] if len(sys.argv) > 1 else "sample.json").read_text()
    )
    k, lo, hi = bounds(data)
    print("normalized k", k, "excess lower expression", lo, "upper expression", hi)
    print(
        "counterexample certified"
        if hi < 0
        else "strict target met"
        if lo > 0
        else "inconclusive"
    )
