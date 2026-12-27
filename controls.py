"""Malformed, one-sided, scaling and independent integral checks."""

import json
from pathlib import Path
import mpmath as mp
from flint import arb, ctx
from compare import Q, average, bounds, refutes


def test():
    s = json.loads(Path("sample.json").read_text())
    k, lo, hi = bounds(s)
    assert lo > arb("0.35") and hi > lo and not refutes(s)
    rect = s["vertices"]
    for patch in (
        dict(vertices=rect[::-1]),
        dict(vertices=rect + [rect[0]]),
        dict(vertices=[rect[i] for i in (2, 0, 3, 1)]),
        dict(k="0"),
        dict(k=1),
        dict(disk=[]),
        dict(plate=[]),
        dict(plate=[["0", "1", "0", "1", "1"]]),
        dict(disk=[["0", "1", "0", "1", "-1"]]),
        dict(mesh=True),
        dict(bits=16),
        dict(mesh=0),
        dict(disk=[["0", "1", "1", "1", "2"]]),
    ):
        try:
            bounds(dict(s, **patch))
        except ValueError:
            continue
        raise AssertionError(patch)
    print("13 malformed inputs rejected")
    alt = dict(s, k="1/10")
    _, a, b = bounds(alt)
    assert a < 0 < b and not refutes(alt)
    print("overlap is not a counterexample")
    # The disk lower bound must ignore charge extending past its rim.
    _, a, b = bounds(dict(s, disk=[["40", "41", "0", "1", "100"]]))
    with ctx.workprec(180):
        assert abs(a - lo) < arb("1e-30") and b > hi
        scaled = dict(
            s, k="1/60", bits=190, vertices=[[str(3 * Q(x)) for x in p] for p in rect]
        )
        for name in ("disk", "plate"):
            scaled[name] = [[str(3 * Q(x)) for x in s[name][0][:4]] + ["7"]]
        y, z, w = bounds(scaled)
        assert max(abs(y - k), abs(z - lo), abs(w - hi)) < arb("1e-30")
        print("exterior source, dilation and charge scaling checked")
        mp.mp.dps = 65
        for B in (1, 7, 53):
            mid = mp.atan2(1, B)
            integral = mp.quad(lambda t: B / mp.cos(t), [0, mid]) + mp.quad(
                lambda t: 1 / mp.sin(t), [mid, mp.pi / 2]
            )
            val = average(tuple(map(Q, [-B, B, -1, 1])), Q(0), Q(0))
            assert abs(val - arb(str(integral / B))) < arb("1e-42")
        print("3 singular central integrals checked in polar coordinates")


if __name__ == "__main__":
    test()
