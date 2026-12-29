"""Independent numerical diagnostics. Only terminal.check uses rigorous intervals."""

from math import exp, log, log1p
from scipy.integrate import quad
from scipy.optimize import brentq
import numpy as np
import mpmath as mp
from terminal import check


def failures():
    tests = [
        (0, "1.710992", "1.711023"),
        (True, "1.710992", "1.711023"),
        (4, "1.710992", "1.711023"),
        (2, "1.711023", "1.710992"),
        (200, "1.000000", "2.000000"),
        (100000, "1.710993", "1.711023"),
        (100000, "1.710992", "1.711022"),
        (100, 0.3, "1.711023"),
        (8, "nan", "1.711023"),
    ]
    for trial in tests:
        try:
            check(*trial)
        except ValueError:
            continue
        raise AssertionError(trial)
    print("Terminal controls rejected", len(tests))


def series():
    # This independent floating estimate uses quadrature and a leading tail.
    # For i>=n, Taylor expansion in 1/i gives the ratio's term 1/i^2+O(1/i^3).
    mp.mp.dps = 50
    z, weights = np.polynomial.legendre.leggauss(24)
    total = (19 - log(20)) * 24 / 361
    for i in range(1, 200001):
        X = 19 * np.log1p((z + 1) / (2 * i))
        X -= np.dot(X, weights) / 2
        total += log1p(np.dot(np.expm1(X), weights) / 2) * 24 / 361
    estimate = total + 1 / 200001
    assert 1.710992 < estimate < 1.711023
    print("Centered Gaussian quadrature + asymptotic tail", format(estimate, ".11f"))
    # Explicitly integrate the singular log at 0 for the first few bins.
    for i in range(7):
        X = lambda y: 19 * mp.log(y)
        direct = mp.log(mp.quad(lambda y: mp.exp(X(y)), [i, i + 1])) - mp.quad(X, [i, i + 1])
        L = lambda x: x * mp.log(x) if x else 0
        closed = mp.log(mp.mpf((i+1)**20-i**20)/20)-19*(L(i+1)-L(i)-1)
        assert abs(direct-closed)<mp.mpf("1e-40")


def model(m, a, b, N):
    # Numerically minimize in log mass and log cell proportions.
    from scipy.optimize import least_squares
    from scipy.special import softmax, logsumexp

    def residuals(x, details=False):
        log_t = np.r_[0, x[:m-1]]
        log_p = np.r_[0, x[m-1:]]
        p = softmax(log_p)
        log_p = log_p-logsumexp(log_p)
        logs = np.r_[log(a)+2*log_t[:-1]-log_t[1:]-2*log_p[:-1],
                     log(b*N)+log_t[-1]-log_p[-1]]
        f = softmax(logs)
        if details:
            return logsumexp(logs)
        g=2*f
        g[-1] /= 2
        return np.r_[g[1:]-f[:-1], (g.sum()*p-g)[1:]]

    solution=least_squares(residuals,np.zeros(2*m-2),gtol=1.e-13,ftol=1.e-13,xtol=1.e-13)
    q=2.**(1-m)
    theory=(1-q)*log(a)+q*log(b*N)+4*(1-q)*log(2)+(2-q)*log(2-q)+q*log(q)
    error=abs(residuals(solution.x,True)-theory)
    assert error<1e-9 and max(abs(solution.fun))<1e-8
    return error


def actual(K, E0):
    # All currents and powers rescaled by exp(E0)/E0^2. At a photon energy
    # E0+x, solve for (0.95 E-u(E))/theta to avoid underflow.
    def optimum(x):
        E = E0+x
        def root(z):
            c=exp(-E-z)
            return exp(-z)/(1-c)*(1+(19*E-z)/(1-c))-1/(1-exp(-E))
        return brentq(root,0,19*E,xtol=1.e-14)

    def current(x,z):
        E=E0+x
        return exp(-x)*(E/E0)**2*(1/(1-exp(-E))-exp(-z)/(1-exp(-E-z)))

    def q(x):
        return current(x,optimum(x))
    # Truncate only this diagnostic, 90 thermal units above E0.
    def integral(f,left,right):
        return quad(f,left,right,epsabs=1.e-10,epsrel=3.e-12)[0]
    J=integral(q,0,90)
    z0=optimum(0)
    upper=90
    loss=0.
    exact=0.
    for i in range(K):
        intercept=log(((i+1)**20-i**20)/20)
        # Voltage equals (19*E0-z0-intercept)/20.
        def j(x):
            return current(x,19*x+z0+intercept)
        def residual(x):
            return integral(j,x,upper)-J
        # Bracket from the limiting edges, allowing further expansion to
        # lower energies while the current density remains positive.
        lo=-log(i+1)
        while residual(lo)<0:
            lo-=.005
            assert j(lo)>0
        lower=brentq(residual,lo,upper,xtol=1.e-13)
        assert j(lower)>0 and abs(residual(lower))<1.e-8
        def gap(x):
            # Compare the two original powers instead of the asymptotic law.
            E=E0+x
            z=optimum(x)
            return ((19*E-z)*current(x,z)-(19*E0-z0-intercept)*j(x))
        loss+=integral(gap,lower,upper)/J
        exact+=intercept-19*((i+1)*log(i+1)-(i*log(i) if i else 0)-1)
        upper=lower
    return loss,exact


if __name__ == "__main__":
    failures()
    series()
    print("Comparison model max log objective error",
          max(model(m,a,b,N) for m in range(2,8) for a,b,N in
              [(1,1.711,30),(.4,2,300), (2,.5,2)]))
    for K in (1,4,8):
        errs=[]
        for E0 in (30,300,3000):
            loss,exact=actual(K,E0)
            print(f"K={K} E0={E0} physical scaled loss={loss:.8f} local limit={exact:.8f}")
            errs.append(abs(loss-exact))
        assert errs[0]>errs[1]>errs[2] and errs[2]<.03
