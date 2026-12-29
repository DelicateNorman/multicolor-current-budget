# A correction at finite string count

## Why the last current matters

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST)  
Revised question and results for review, 29 December 2026

We thank the [reviewer of #11405](https://github.com/OpenRSI-Foundation/physics-commons/issues/11405#issuecomment-8163296154) for proposing a limiting optimization for the original question and predicting its large-parameter constant. We establish both below. References to numbered pages 1–23 refer to the accompanying [base analysis](proof.pdf).

Use the exact photovoltaic model on pages 2–3, with arbitrary wiring. Set $N_m=\lceil\exp(\lambda 2^m)\rceil$, $\lambda>0$, and use natural logarithms. Write
$$
 \mathcal C(\lambda)=\lim_{m\to\infty}N_m^2D(N_m,m).
$$
Theorem 1 gives a formula independent of the finite-cell designs.

**Revised question.** Does the limit
$$
 \boxed{\,\lim_{m\to\infty}2^m
 \left[N_m^2D(N_m,m)-
 \mathcal C\left(\lambda-\frac{m\log 2}{2^m}\right)\right]\,}
$$
exist as a finite number for every fixed $\lambda>0$? Only sufficiently large $m$ enter. If yes, determine it as a function of $\lambda$. An integral or variational characterization independent of the unknown finite-device optima, with proof of convergence, suffices. A negative answer should prove failure at a specified parameter or in a proved nonempty range.

The last few cells face an unbounded energy range. In a model retaining their linear cost, the natural change in effective $\log N$ is $-m\log 2$. Below we calculate that shift exactly for the model, and derive a local terminal cost from the physical law. Whether this shift leaves a well-defined correction for the full converter is open here.

\newpage

# The continuum coefficient

Use $s$, $Q$, $U$ and $W$ from pages 6 and 16. A current denoted by $J$ is divided by $Q$ throughout. Write $w(t)$ for the decreasing rearrangement of $W$ in Lebesgue measure, with $t$ measured from the high-weight end. Set
$$
 a=\frac{Q(1-\theta)^2}{24I\theta}.
$$
Then
$$
 W(1-r)\sim a/r^2,\qquad W(r)\asymp r^{-3/2},
 \qquad w(t)\sim a/t^2\quad(r,t\downarrow0).
$$
Indeed $1-s\sim E^2e^{-E}/Q\sim q(E)/Q$ by page 6, so $(1-s)U'(s)\to1-\theta$. Apply page 7 at the optimum and the definition of $W$. At large threshold $z$, the high half has superlevel length asymptotic to $\sqrt{a/z}$ by squeezing, while the low half contributes $O(z^{-2/3})$. This proves the rearrangement claim. Globally $w(t)\asymp t^{-2}$ by strict positivity. The implicit optimum and $s(E)$ are real analytic in the interior by $P_{vv}<0$ and $ds/dE>0$, hence $W$ is real analytic there and nonconstant. Level sets have measure zero.

**Theorem 1.** The leading limit exists. Take all strictly decreasing sequences
$$
 1=t_0>t_1>\cdots>0,\qquad
 \limsup_{r\to\infty}2^{-r}\log t_r\le-2\lambda.
 \tag{7}
$$
With $\ell_r=t_r-t_{r+1}$ and $B_r=\int_{t_{r+1}}^{t_r}w(t)\,dt$, one has
$$
 \mathcal C(\lambda)=\inf\left(\sum_{r\ge0}g_r\right)^3,
 \qquad g_r=(\ell_r^2 B_r)^{1/3}.
 \tag{8}
$$
Moreover $e^{-2\lambda}\mathcal C(\lambda)\to64a$ as $\lambda\to\infty$.

The order of limits in this result is essential. Pages 8–15 give uniform bounds on orders only. They do not identify a finite-size correction.

\newpage

# Sorting the continuum currents

In the reviewer's formulation choose nonincreasing positive scaled currents $y_r$ and a measurable partition $A_r$ of $(0,1)$ up to null sets. Require
$$
 \sum_r |A_r|/y_r\le1,\qquad
 \limsup_r 2^{-r}\log T_r^+\le-2\lambda,
 \quad T_r^+=\left|(\tfrac12,1)\cap\bigcup_{j\ge r}A_j\right|.
$$
The objective is $F=\sum_r y_r^2\int_{A_r}W$. Consider finite $F$. Every $T_r^+$ is positive, since finitely many positive currents cannot cover an entire high half at finite cost. In fact for large $r$,
$$
 F\ge c y_r^2\int_{T_{r+1}^+}^{1/2}\frac{du}{u^2}
 \ge c' y_r^2/T_{r+1}^+ .
$$
Here the larger currents occupy the complement of a set of size $T_{r+1}^+$ in that half and $W(1-u)\ge c/u^2$. Thus the **whole** remaining mass $t_r=\sum_{j\ge r}|A_j|$ obeys (7)'s exponential bound, since $t_r\le y_r$. Empty labels may be dropped, which only strengthens the bound.

For fixed masses put the largest currents on the smallest weights. This decreases the objective by layer cake. Each superlevel set of current squared has prescribed size and the least integral of $W$ on such a set is attained at the bottom of its range. The count is unchanged and the whole-mass bound implies the required high-half bound after sorting.

Finally Hölder gives
$$
 \sum g_r\le\left(\sum y_r^2 B_r\right)^{1/3}
                     \left(\sum\ell_r/y_r\right)^{2/3}.
$$
For finite $G=\sum g_r$, equality with count one holds at $y_r=G(\ell_r/B_r)^{1/3}$, a nonincreasing sequence. Thus the two infima agree. The same lower comparison applies to fractional assignments with measurable weights summing to one, by using an auxiliary uniform coordinate.

\newpage

# Lower bound from physical designs

Take $N=N_m$ and a sequence with $N^2\Delta$ bounded, along a subsequence giving a lower limit. Such near minimizers exist by (1). Order all distinct normalized currents in decreasing order starting at rank zero, and pad with zeros to length $m$. Write $y_{r,N}=NJ_{r,N}$ and $A_{r,N}$ for the corresponding union of intervals in mass. A rank missing from a half contributes no mass there.

The high-half tail after removing the first $r$ ranks has at most $m-r$ distinct currents. These are the smallest currents present there. By (5) the remaining high-half mass satisfies
$$
 T^+_{r,N}\le C \exp(-2\lambda 2^r),\qquad 0\le r\le m.
$$
For large fixed $r$ this is below $1/4$. Apply the proof of (4) directly to all cells in the first $r+1$ ranks, even if rank $r$ is absent on this half. The high-half complement has measure $T^+_{r+1,N}$. Thus
$$
 y_{r,N}\le C(N^{-1}+\sqrt{T^+_{r+1,N}}).
$$
Equation (3) on both halves bounds the remaining total mass at rank $r$ and higher, including discarded spectrum, by $C(y_{r,N}+\Delta^{2/3})$. In particular no positive mass can escape to divergent ranks.

Pass diagonally to limits $y_r\in[0,\infty]$ and weak-star limits of the indicators in $L^\infty(0,1)$, denoted by $f_r$. This uses separability of $L^1$. The tail estimates and vanishing discarded mass imply $\sum f_r=1$ almost everywhere. They also pass to the high-half constraint. A rank with $y_r=0$ has zero limiting mass by (3). If $y_r=\infty$, every cell at that rank has $h\ge J_{r,N}/C_0$. The global lower bound $c h^3$ in (2) then gives $N^2\Delta\ge c' y_{r,N}^2 |A_{r,N}|$, so this rank also has zero limiting mass.

\newpage

# Interior cost and disappearing tails

For finitely many ranks with $0<y_r<\infty$, restrict first to a compact interior band. Page 19 gives $J/h\to1$ in measure there. Off an exceptional set of vanishing measure, $Nh$ is consequently as close as desired to the corresponding $y_r$ for these ranks. Use full cells contained in the band and omit the two boundary cells whose lengths vanish. The local lower estimate on page 16 can be written as
$$
 (1-o(1))\int_{\rm cell} W(s)(Nh)^2\,ds
$$
for scaled loss. The cell count divided by $N$ is obtained by integrating $1/(Nh)$. Both bounds pass to the fractional assignments by weak-star convergence, using the bounded continuous weight on the band and discarding the exceptional set before taking lower bounds.

Expand the bands and the finite rank sets by monotone convergence. Removing zero-mass ranks leaves
$$
 \liminf N^2\Delta\ge\sum_r y_r^2\int f_r W,\qquad
 \sum_r y_r^{-1}\int f_r\le1 .
$$
The sorting argument proves the desired lower bound.

## A useful strengthening for recovery

For a partition with finite $G$, put $u_r=t_r^2/t_{r+1}$. Since $w(t)\asymp t^{-2}$,
$$
 g_r\asymp(1-t_{r+1}/t_r)u_r^{1/3}.
$$
Hence $u_r\to0$. For ratios at most $1/2$ this follows from $g_r\to0$, and for larger ratios use $u_r\le2t_r$. Iterating $2\log t_j=\log u_j+\log t_{j+1}$ from $j=R$ and applying (7) gives
$$
 t_R\,e^{2\lambda 2^R}\le\sup_{j\ge R}u_j\longrightarrow0 .
 \tag{9}
$$
This strengthening allows the same finite list of currents to be used at both physical ends with negligible extra cost.

\newpage

# Recovery with exact currents

Fix $0<\epsilon<1/8$, then a large rank $R$. We will use $R$ current levels in the interior and $k=m-R$ levels shared by the two tails. Take $H=C_1t_R$ with a sufficiently large fixed $C_1$. On $[H,1-H]$, $W\le C_2/H^2<w(t_R)$ by the endpoint estimates, for all large $R$. Hence only the first $R$ sorted classes are needed there. Take $R$ large enough that $H<1/8$ and $\lambda2^R\ge1$.

For the tails use the high-energy construction of pages 13–15 at both ends, now including its last level. Specifically for $1\le j\le k$ take
$$
 T_j=H\,16^{-(k-j)}N^{-(2^{1-j}-2^{1-k})},
 \qquad J_j=\frac{K_0\,2^{k-j}T_j}{\epsilon N}.
$$
Starting at the top and at low mass $N^{-4}$, march inwards with endpoint voltages until first reaching distance $T_j$ on each side. Uniformly $J_j/T_j=o(1)$, $N^{-4}=o(T_1)$ and the targets grow by at least a factor 16. The final distances are in $[H,H+J_k]$. The normalized currents coincide exactly across both halves by page 12. Each stage takes at most $2 C_0 T_j/J_j$ cells per half. With fixed large $K_0$, both tails together use at most $\epsilon N$ cells.

The first stage costs $O(J_1)$ and subsequent stages cost $O(J_j^2/T_{j-1})$ by the same estimates as page 14, also on the low half. Substitution and summation, with the discarded loss included, give
$$
 N^2\Delta_{\rm tails}
 \le C\epsilon^{-2} H N^{2^{1-k}}+O(N^{-4}).
$$
Indeed $2(2^{1-j})=2^{1-(j-1)}$ and the geometric factor for $j\ge2$ is $16\cdot4^{-(k-j)}$. As $m\to\infty$ the power of $N$ tends to $\exp(2\lambda2^R)$. By (9) the resulting bound tends to zero as $R\to\infty$ at fixed $\epsilon$.

\newpage

# Filling the center

The fixed interval $[H,1-H]$ is partitioned into finitely many intervals of positive lengths $d_i$ with labels $r(i)<R$. Indeed each of the finitely many weight thresholds has finitely many preimages on this compact band by analyticity. Ignore isolated boundary points. Use the currents $y_r$ from the equality case of Hölder and put $z_i=y_{r(i)}/(1-2\epsilon)$. For each interval prescribe $\lfloor N d_i/z_i\rfloor$ cells with normalized current $\tau z_i/N$, where $\tau$ is a single scale factor near one. The count is at most $(1-2\epsilon)N$ by the continuum count. All these counts are positive eventually.

Use voltage $U(s+h/2)$ in a cell starting at $s$ of width $h$. On a slightly larger compact interval this is allowed for small $h$, and the resulting current is smooth with expansion $h+O(h^2)$ and derivative in $h$ tending uniformly to one. Hence it has a continuous local inverse. Starting at the actual lower join, march through all prescribed cells. Their widths are $\tau z_i/N+O(N^{-2})$. For $\tau$ in a sufficiently small fixed neighborhood of one this stays in the larger band by summation up to any stopping point.

The final edge is $H+\tau(1-2H)+O(1/N)$, uniformly, including floors and the initial join error. The desired upper join is $1-H+O(1/N)$. By continuity some $\tau=1+O(1/N)$ fills the center exactly. In particular separated intervals assigned the same label maintain exactly equal current.

The voltage at the midpoint has the same leading loss as the best constant, by the Taylor argument on page 16. The joins move by $O(1/N)$ at fixed $R,\epsilon$, so the limiting scaled interior loss is
$$
 \sum_i z_i^2\int_{\text{interval }i}W
 \le (1-2\epsilon)^{-2}G^3 .
$$
Let $m\to\infty$, $R\to\infty$ and finally $\epsilon\downarrow0$. Taking the infimum proves (8). The next page also supplies explicit partitions of finite cost.

\newpage

# Large crossover parameter

For the upper bound choose
$$
 t_r=2^{-3r}\exp[-2\lambda(2^r-1)].
$$
Then $u_r^{1/3}=2^{1-r}\exp(2\lambda/3)$, so $G$ is finite. As $\lambda\to\infty$, $g_r/u_r^{1/3}\to a^{1/3}$ uniformly. Indeed $t_{r+1}/t_r\to0$ uniformly. The integrals of $w$ have asymptotic $a/t_{r+1}$, also for $r=0$, by splitting at a fixed small cutoff and using $w(t)\sim a/t^2$. Thus $\limsup e^{-2\lambda/3}\inf G\le4a^{1/3}$.

For the lower bound restrict to $G\le C e^{2\lambda/3}$ with fixed sufficiently large $C$. The ratio split above (9) yields $\sup u_j\le C' e^{2\lambda}$, so
$$
 t_r\le C'\exp[-2\lambda(2^r-1)],\qquad
 \sum t_r^{1/3}=O(1)\quad(\lambda\ge1).
$$
For $0<\delta<a$ choose $\xi>0$ such that $w(t)\ge(a-\delta)t^{-2}$ for $t\le\xi$. Then
$$
 g_r\ge(a-\delta)^{1/3}u_r^{1/3}-C_\delta t_r^{1/3}.
$$
Indeed integration up to $\min(t_r,\xi)$ bounds $B_r$ below by $(a-\delta)(1/t_{r+1}-1/t_r-1/\xi)$, even if this is negative. Use subadditivity of the cube root on nonnegative numbers and $\ell_r\le t_r$. The factor $1-t_{r+1}/t_r$ in the resulting main term costs at most another $t_r^{1/3}$.

Put $p_r=2^{-r-1}$. Then $\sum_{r<n}p_r\log u_r=-2^{-n}\log t_n$ and $-\sum p_r\log p_r=\log 4$. Jensen applied to $\log(u_r^{1/3}/p_r)$ with weights $p_r$ normalized on the first $n$ terms gives $\sum u_r^{1/3}\ge4e^{2\lambda/3}$ on taking the limit using (7). Let first $\lambda\to\infty$ and then $\delta\downarrow0$. Cubing proves the constant $64a=8Q(1-\theta)^2/(3I\theta)$.

\newpage

# The physical terminal cells

We derive an exact limiting cost for any **fixed** number $K$ of contiguous windows at the highest energies sharing normalized current $J\downarrow0$. They cover $0<r<r_K$ in $r=1-s$, with the free edge $r_K$ also optimized. Let $D_K^{\rm end}(J)$ denote their infimal sum of losses, ignoring the rest of the spectrum. Put $\gamma=(1-\theta)/\theta=19$.

**Proposition 2.** One has
$$
 \lim_{J\downarrow0}\frac{D_K^{\rm end}(J)}J=b_K
 =\frac{Q\theta}{I}\sum_{i=0}^{K-1}
 \left[\log\int_i^{i+1}z^\gamma dz-\gamma\int_i^{i+1}\log z\,dz\right].
$$
The series $b=\lim_{K\to\infty}b_K$ is finite and strictly positive.

## The local limit

Write $U_J=U(1-J)$. From $r U'(1-r)\to1-\theta$, for each fixed $z>0$,
$$
 U(1-Jz)-U_J\longrightarrow-(1-\theta)\log z.
$$
At $v=U_J+\theta x$, for bounded $x$ converging to $x_0$, the loss density on page 7 satisfies
$$
 L(1-Jz,v)\longrightarrow
 \frac{Q\theta}{I}\big(e^{x_0} z^\gamma-1-x_0-\gamma\log z\big).
$$
Indeed at energy $E$ write $C_u=C(E,u)$, $C_v=C(E,v)$. The density divided by $Q/I$ equals
$$
 u-v+\theta\frac vu\frac{C_v/C_u-1}{1+C_u}
$$
by the optimality equation. Here $C_v/C_u\sim e^{(v-u)/\theta}$ at fixed $z$. For $0<z\le M$ and bounded $x$, $v-u$ is bounded above uniformly, $E-v$ tends uniformly to infinity, and $|u-v|\le C_M(1+|\log z|)$ by page 6. Thus the density has an integrable majorant and $j(E,v)/q(E)=1+o(1)$ uniformly on this range.

\newpage

# Exact terminal matching

For any fixed choices $x_i$ use voltages $U_J+\theta x_i$ from high to low energies. The uniform current estimate on $0<z\le 2K+1$ gives positive densities and permits moving the next boundary until the normalized current equals $J$ by continuity. These voltages lie below every corresponding lower photon energy for small $J$. The edges in units of $J$ tend successively to $0,1,\ldots,K$.

Conversely restrict to configurations with loss $O(J)$ as provided by this construction. Each width $h$ tends to zero by the cell lower bound, so all windows are at high energy. The current bound gives $h\ge J/C_0$. Also $h=O(J)$ by the inefficient-cell estimate on page 9, since the ideal density is bounded below on the high half. In the half of each window closer to its **larger** $r$ edge we therefore have $c\le z\le C_K$, so $U=U_J+O(1)$ there.

On that half the voltage must be $U_J+O(1)$. Indeed for deviations beyond a fixed small positive distance the loss grows at least linearly with the deviation by convexity and the uniform local quadratic lower bound on page 7. An unbounded deviation would cost more than $O(J)$ on this half alone. Thus along a subsequence all the $x_i$ converge, the same current estimate forces the same limiting edges, and dominated convergence gives the limiting objective of the preceding page.

The integral over $[i,i+1]$ is uniquely minimized when $e^{x_i}\int_i^{i+1} z^\gamma dz=1$. This proves the formula on both sides.

## Series bound

Each summand is positive by strict Jensen. For $i\ge1$, $X=\gamma\log z$ with $z$ uniform on $[i,i+1]$ has range at most $\gamma/i$. The second derivative of $\log\mathbb E e^{tX}$ is a tilted variance, bounded by $\gamma^2/(4i^2)$ by comparison with the midpoint of the range. Integration twice gives a summand at most $\gamma^2/(8i^2)$. This proves convergence and a rigorous remainder bound. The fixed-$K$ result alone does not describe optimal wiring in the terminal region.

\newpage

# A solvable comparison for the shift

On well separated high-energy ranks with remaining masses $t_r$, the contribution to the scaled loss suggested by (8) at cell fractions $p_r$ is $a t_r^2/(p_r^2 t_{r+1})$. A terminal cost $bJ$ with $J=t_{m-1}/(N p_{m-1})$ gives a different last term. To isolate the effect of this change consider the **comparison model**
$$
 M_m(N)=\inf\left[\sum_{r=0}^{m-2}
 \frac{a t_r^2}{p_r^2 t_{r+1}}
 +\frac{b N t_{m-1}}{p_{m-1}}\right],
$$
where $t_0=1$, the other $t_r>0$ are free and $p_r>0$ sum to one. This simplifies the weight and ignores ordering and all matching constraints. We do not use it as a bound for $D$.

**Proposition 3.** Write $q_0=2^{1-m}$ and $d=2-q_0$. Then
$$
 \log M_m=(1-q_0)\log a+q_0\log(bN)
 +4(1-q_0)\log2+d\log d+q_0\log q_0 .
$$

Indeed assign weights $\omega_r=2^{-r-1}$ for $r<m-1$ and $\omega_{m-1}=q_0$ to the successive terms $X_r$. Weighted arithmetic-geometric mean bounds $\log\sum X_r$ below by $\sum\omega_r\log(X_r/\omega_r)$. All $\log t_r$ cancel. Equality for given $p$ can be achieved by solving $X_r=\omega_r M$ in order for the next $t_{r+1}$ using $M$ equal to the exponential of the bound. Cancellation then ensures the last equality.

In the remaining minimum the coefficients of $-\log p_r$ are $e_r=2\omega_r$ except $e_{m-1}=q_0$. Their sum is $d$. Strict convexity gives $p_r=e_r/d$. Substitution using $-\sum\omega_r\log\omega_r=2(1-q_0)\log 2$ proves the identity, including $m=1$.

\newpage

# What the correction tests

At $N=N_m$, write $\lambda_m=\lambda-m(\log2)2^{-m}$. The exact model gives
$$
 2^m\log\frac{M_m(N_m)}{64a e^{2\lambda_m}}
 \ \longrightarrow\ 2\left(\log\frac{b}{16a}-1\right).
$$
Indeed $q_0\log N_m=2\lambda+o(q_0)$ and
$d\log d=2\log2-q_0(1+\log2)+O(q_0^2)$. The term $q_0\log q_0$ gives the shift. At the level of **differences** the limiting model correction is the displayed constant times $64a e^{2\lambda}$.

This explains the proposed centering. In the physical question the full function $\mathcal C$ is evaluated at $\lambda_m$. Replacing it by the exponential equivalent from Theorem 1 at fixed $\lambda$ would introduce an uncontrolled leading error. The proposed comparison also avoids assuming differentiability of $\mathcal C$.

## What remains to prove

The cutoff $R$ in the recovery proof was fixed before taking $m$ large. Neither its error nor the error from sorting actual cell widths is controlled there at order $2^{-m}$. Proposition 2 first takes the current to zero at fixed $K$. It does not establish that the highest-energy cells stay on one current for a growing number of windows. In addition, the physical current levels can serve disjoint bands. An analysis of the correction must allow for such designs or exclude their effect at this precision.

A useful numerical check is the dimensionless ratio
$$
 \frac ba=\frac{24}{\gamma^2}
 \sum_{i=0}^\infty\left[
 \log\frac{(i+1)^{20}-i^{20}}{20}
 -19\big((i+1)\log(i+1)-i\log i-1\big)\right],
$$
where $0\log0=0$. The accompanying program uses ball arithmetic and the proved tail bound. This check and the comparison model do not certify the physical correction.
