"""Certified enclosure for b/a from Proposition 2 of correction.md."""

import re
from flint import arb, ctx


def enclosure(n):
    if type(n) is not int or not 2 <= n <= 1000000:
        raise ValueError("summation limit")
    ctx.prec = 176
    acc = arb(0)
    last = arb(0)
    for i in range(n):
        k = arb(i + 1)
        current = k * k.log()
        term = (arb((i + 1) ** 20 - i**20) / 20).log() - 19 * (current - last - 1)
        if not term > 0:
            raise ValueError("uncertified summand")
        acc += term
        last = current
    lower = 24 * acc / 361
    upper = lower + arb(3) / (n - 1)
    return lower, upper


def check(n, left, right):
    if any(type(x) is not str or not re.fullmatch(r"[0-9]\.[0-9]{6}", x)
           for x in (left, right)):
        raise ValueError("decimal endpoint")
    lo, hi = enclosure(n)
    a, b = arb(left), arb(right)
    if not (0 < a < lo < hi < b and b - a < arb("0.000050")):
        raise ValueError("inadequate enclosure")
    return lo, hi


if __name__ == "__main__":
    print("b/a", *check(100000, "1.710992", "1.711023"))
