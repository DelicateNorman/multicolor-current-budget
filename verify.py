"""Exact-current existence by bracketing the cell voltages using real balls."""

import sys
import json
from flint import arb, ctx
from fractions import Fraction


def number(x):
    q = Fraction(x)
    return arb(q.numerator) / q.denominator


def require(ok):
    if not ok:
        raise ValueError("invalid or uncertified design")


def tail(x, v, t):
    if x is None:
        return arb(0)
    z = ((v - x) / t).exp()
    require(z > 0 and z < 1)
    return t * (
        -x * x * (1 - z).log() + 2 * t * x * z.polylog(2) + 2 * t * t * z.polylog(3)
    )


def flux(left, right, v):
    def val(x):
        return tail(x, arb(0), arb(1)) - tail(x, v, arb(1) / 20)

    return val(left) - val(right)


def verify(d):
    ctx.prec = 144
    groups = d["groups"]
    n = len(groups)
    require(type(d["N"]) is int and 1 <= n <= d["N"])
    require(len(d["edges"]) == len(d["windows"]) == n)
    require(all(type(k) is int for k in groups))
    require(type(d["m"]) is int and 1 <= len(d["currents"]) <= d["m"])
    require(set(groups) == set(range(len(d["currents"]))))
    e = [number(x) for x in d["edges"]] + [None]
    current = [number(x) for x in d["currents"]]
    low = arb(0)
    high = arb(0)
    for i, k in enumerate(groups):
        left, right = e[i : i + 2]
        a, b = map(number, d["windows"][i])
        j = current[k]
        require(j > 0 and (right is None or right > left))
        require(a >= 0 and b > a and b < left)
        require(flux(left, right, a) > j and flux(left, right, b) < j)
        low += a * j
        high += b * j
    q = arb.pi() ** 4 / 15
    require(low / q > number(d["min"]) and high / q < number(d["max"]))
    return (low / q).union(high / q)


if __name__ == "__main__":
    for d in json.load(open(sys.argv[1])):
        print("PASS", d["N"], d["m"], verify(d))
