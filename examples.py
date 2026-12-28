"""Choose a few nonoptimal shared currents, band edges and voltage brackets."""

import json
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from verify import verify


def tail(x):
    return quad(lambda y: y * y * np.exp(-y) / (-np.expm1(-y)), x, 100, epsabs=2e-14)[0]


def flux(left, right, v):
    def cold(x):
        z = np.exp(20 * (v - x))
        return x * x * z / (1 - z)

    return (
        tail(left)
        - tail(right)
        - quad(cold, left, min(left + 3, right), epsabs=2e-14, epsrel=2e-13)[0]
    )


def design(n, m):
    labels = [0] * n if m == 1 else [0] * (n // 4) + [1] * (n // 2) + [0] * (n // 4)
    w = [1] if m == 1 else [0.22, 1]
    floor = 0.25
    delta = tail(floor) / sum(w[k] for k in labels)
    J = [round(delta * val * 0.974, 11) for val in w]
    mass = tail(floor)
    e = [floor]
    for k in labels[:-1]:
        mass -= delta * w[k]
        x = brentq(lambda t: tail(t) - mass, floor, 80)
        e.append(round(x, 11))
    win = []
    for left, right, k in zip(e, e[1:] + [100.0], labels):
        gap = 0.01
        while flux(left, right, left - gap) > J[k]:
            gap *= 0.5
        v = brentq(lambda v: flux(left, right, v) - J[k], 0, left - gap)
        win.append([f"{v - 1e-7:.10f}", f"{v + 1e-7:.10f}"])
    power = sum(J[k] * float(a) for k, (a, b) in zip(labels, win)) / (np.pi**4 / 15)
    low = int(1e5 * power) - 1
    d = dict(
        N=n,
        m=m,
        groups=labels,
        edges=list(map(str, e)),
        windows=win,
        currents=list(map(str, J)),
        min=f"{low / 1e5:.5f}",
        max=f"{(low + 3) / 1e5:.5f}",
    )
    print(n, m, d["min"], d["max"], verify(d))
    return d


if __name__ == "__main__":
    rows = [design(n, m) for n in [16, 48, 96] for m in [1, 2]]
    Path("samples.json").write_text(json.dumps(rows, indent=2) + "\n")
