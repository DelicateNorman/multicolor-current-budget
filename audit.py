"""Check the same brackets by direct quadrature and test five bad designs."""

import json
from copy import deepcopy
from examples import flux
from verify import verify

rows = json.load(open("samples.json"))
minimum = 1.0
for d in rows:
    edges = list(map(float, d["edges"])) + [100.0]
    for a, b, k, (lo, hi) in zip(edges, edges[1:], d["groups"], d["windows"]):
        j = float(d["currents"][k])
        minimum = min(minimum, flux(a, b, float(lo)) - j, j - flux(a, b, float(hi)))
print("minimum floating margin", minimum)
assert minimum > 1e-12
for key, val in [
    ("m", 1),
    ("min", "0.9"),
    ("currents", [".05", ".05"]),
    ("N", 12),
    ("edges", ["0"] + rows[-1]["edges"][1:]),
]:
    d = deepcopy(rows[-1])
    d[key] = val
    try:
        verify(d)
    except ValueError:
        continue
    raise AssertionError("unexpected acceptance")
print("five negative controls rejected")
