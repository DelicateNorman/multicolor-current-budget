# How many independently operated solar strings?

## A crossover problem for ideal split-spectrum photovoltaics

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST)  
New question and supporting results for review

Suppose a spectrum splitter sends each color interval to its own ideal photovoltaic junction. The cells are wired in series within strings, with a separate operating current for each string. How closely can the power approach the limit of independent conversion at every photon energy?

We ask for the leading loss coefficient where the number of strings is just sufficient to attain the order of independently operated cells. The coefficient problem keeps the full Planck tails. A fixed numerical cutoff in the high-energy tail would change the asymptotics.

Our results for review include matching orders uniformly in both resource counts. If cells sharing a current may come from separate spectral bands, the string threshold is $\log_2\log N+O(1)$ for $N$ cells. If each string must occupy one consecutive part of the spectrum, it is $\tfrac32\log_2\log N+O(1)$. We also show a strict penalty in the coefficient at the crossover.

These conclusions concern an ideal detailed-balance model. In particular they count operating currents, not the fabrication cost of spectral routing, matching contacts or power electronics.

\newpage

# Detailed balance

Use units $k_B T_{\rm hot}=1$ and write $v$ for charge times operating voltage in those units. Take the cell temperature ratio $\theta=1/20$. Assume full optical concentration, equal input and emission mode factors, reciprocal step windows with unit yield, radiative recombination only and no exchange of luminescence between cells. For $0\le v<E$ put
$$
 H(E)=\frac1{e^E-1},\qquad
 C(E,v)=\frac1{e^{(E-v)/\theta}-1},
$$
$$
 j(E,v)=E^2(H(E)-C(E,v)),\qquad P(E,v)=v j(E,v).
$$
Only common dimensional prefactors are removed. The flux is the net transfer from a hot blackbody into a cold photon reservoir with chemical potential $v$, restricted to the assigned interval. The incident power for normalization is
$$
 I=\int_0^\infty E^3 H(E)\,dE=\pi^4/15 .
$$
All cells have the same area convention and receive disjoint spectral channels. Within the active spectrum each mode is sent to one cell. There is no extra area weighting, current multiplication, parallel subdivision or deliberate attenuation inside a channel.

The continuum reference is
$$
 \eta_* = I^{-1}\int_0^\infty\max_{0\le v<E} P(E,v)\,dE.
$$
This is an upper bound even if the electrical constraints are completely removed.

\newpage

# Resource counts and open question

For positive integers $N,m$ choose $1\le n\le N$ and
$$
 0<e_0<e_1<\cdots<e_{n-1}<e_n=\infty .
$$
Photons below $e_0$ are unused. Each cell $i$ takes $[e_{i-1},e_i)$ at constant $0\le v_i<e_{i-1}$, with positive total current
$$
 J_i=\int_{e_{i-1}}^{e_i} j(E,v_i)\,dE .
$$
Partition the cells into at most $m$ strings, with **equal $J_i$ within each string**. Different strings may operate independently. Cell indices in one string need not be consecutive. Define
$$
 D(N,m)=\eta_*-\sup I^{-1}\sum_i v_i J_i .
$$
The supremum includes the lower cutoff, all interval boundaries, voltages and wiring. Let $D_{\rm ord}$ denote the analogous gap with consecutive indices required in each string.

**Question.** For each fixed real $\lambda>0$ put $N_m=\lceil\exp(\lambda\,2^m)\rceil$. Does the limit
$$
 \mathcal C(\lambda)=\lim_{m\to\infty}N_m^2 D(N_m,m)
$$
exist, and if so determine it as a function of $\lambda$.

The question is about unrestricted wiring. The ordered case is a comparison illustrating why separate spectral bands on the same string matter. A limiting optimization principle with proved convergence and no unknown discrete sequence in its definition would count.

\newpage

# Results for review

Put
$$
 \gamma_m=\min_{h,l\ge1,\ h+l\le m+1}\max(2^{-h},4^{-l}),
$$
with integer indices. With constants independent of $N,m$, for all sufficiently large $N$,
$$
 \begin{aligned}
 D(N,m)&\asymp N^{-2+2\cdot 2^{-m}},\\
 D_{\rm ord}(N,m)&\asymp N^{-2+2\gamma_m}.
 \end{aligned} \tag{1}
$$
Here $\asymp$ means bounded above and below by fixed positive multiples. In particular (1) includes the single-string order $N^{-1}$ and independent order $N^{-2}$. The two thresholds on page 1 follow since $\gamma_m\asymp2^{-2m/3}$. More precisely to have gap $O(N^{-2})$ it is necessary and sufficient to be above the indicated leading string count minus a bounded constant.

There is a constant $C_*>0$, given below by a one-dimensional integral, with $N^2D(N,N)\to C_*$. At the scaling on page 3,
$$
 C_*<\liminf N_m^2D(N_m,m)
 \le\limsup N_m^2D(N_m,m)<\infty.
$$
Both limits in the sense of lower and upper limits are comparable to $e^{2\lambda}$ with universal constants for the specified model. The strict comparison with $C_*$ is a separate argument. It cannot be deduced just by comparing orders.

\newpage

# The optimal monochromatic current

There is a unique maximizer $u(E)$ of $P(E,\cdot)$, strictly between zero and $(1-\theta)E$. Indeed $P_v$ starts positive and is negative at the latter point; furthermore
$$
 -P_{vv}=\frac{E^2}{\theta} C(1+C)
 \left(2+\frac v\theta(1+2C)\right)>0 .
$$
Set $q(E)=j(E,u(E))$, and on this page evaluate $C$ at $u$. Write $b=u/\theta$. Optimality gives
$$
 H=C+b C(1+C),\qquad q=E^2 b C(1+C).
$$
The optimum is smooth by strict curvature. Implicit differentiation gives
$$
 u'=\frac{(1-\theta)[1+b(1+2C)]-\theta b^2 C(1+C)}
              {2+b(1+2C)} .
$$
It is positive: $b C<(1-\theta)/\theta$ since $C\le H<1/E$. Thus the subtracted term is smaller than $(1-\theta)b(1+C)$.

As $E\downarrow0$, $u(E)/E\to1-\sqrt\theta$ and $q(E)/E\to1-\sqrt\theta$. To see this substitute $u=yE$ and divide the power by $E^2$. It converges smoothly on $0\le y\le1-\theta$ to $y(1-\theta/(1-y))$, with unique nondegenerate interior maximum. The smooth extension gives the same limit for $u'$ as for $u/E$.

\newpage

# A mass coordinate for the spectrum

As $E\to\infty$, $u(E)\to\infty$: a bounded subsequence would give $H=O(e^{-E/\theta})$ by the optimality equation. Since $C\le H$, that equation gives $C/H\to0$, $q\sim E^2e^{-E}$, and $b C(1+C)\le H$. The derivative formula now yields $u'\to1-\theta$.

Thus on the whole spectrum
$$
 u\asymp E,\quad u'\asymp1,\quad q\asymp E^2H .
$$
Use normalized mass
$$
 Q=\int_0^\infty q(E)dE,\qquad s=Q^{-1}\int_0^E q(y)dy .
$$
This is a coordinate on $(0,1)$. At the low end $s\asymp E^2$ and at the high end $1-s\asymp E^2 e^{-E}$. Consequently for $U(s)=u(E(s))$,
$$
 U'(s)\asymp
 \begin{cases}
 s^{-1/2},&s\le1/2,\\
 (1-s)^{-1},&s\ge1/2.
 \end{cases}
$$

In this coordinate call an interval's length $h$ its mass. Write $J$ below for the cell current **divided by $Q$**. For every positive-current cell $J\le C_0 h$, because $j\le E^2H$. Conversely the voltage $u(E_{\rm low})$ at the cell's lower photon energy ensures $J\ge h$ by monotonicity. We call this the endpoint voltage.

\newpage

# Pointwise loss comparisons

Loss per unit $s$ from voltage $v$ is
$$
 L(s,v)=\frac QI\,\frac{P(E,u)-P(E,v)}{q(E)}.
$$
At the low end $s\le1/2$ this is bounded below by $c_0(v-U)^2/\sqrt s$, and above by $C_0(v-U)^2/\sqrt s$ when $0\le v\le U$. Indeed for bounded $E$ the curvature on page 5 is bounded below by a positive constant (use $v=0$) and above uniformly up to $u$ since $E-u\ge\theta E$. Divide by $q\asymp E$ there.

At the high end $s\ge1/2$,
$$
 L\ge c_0\min((v-U)^2,1),\qquad
 L\le C_0\min((v-U)^2,U-v)\quad(v\le U).
$$
At the optimum the curvature divided by $q$ is
$$
 \frac1\theta\left(2/b+1+2C\right).
$$
It stays comparable to one at high energies. On any fixed sufficiently small distance around $u$ the normalized curvature stays comparable to one too, by the exponential formula for $C$ and a uniform positive gap $E-u$ on this half. Concavity extends the lower bound farther out. To the left curvature only decreases and $P_v\le E^2H\le C_0 q$, giving the upper bound.

Constants denoted by $c_0,C_0$ can vary between uses. On unused spectrum the loss density is $(Q/I)U(s)$, not a loss at a fitted voltage.

\newpage

# Cell loss at either end

On one half write $r$ for distance in mass from that end: $s$ on the low half, $1-s$ on the high half. Put
$$
 \alpha=\tfrac32\ \text{at low energy},\qquad
 \alpha=2\ \text{at high energy}.
$$
For an interval $r\in[d,d+h]$ within a half, its loss obeys
$$
 \text{loss}\ \ge c_0 \frac{h^3}{(d+h)^\alpha}, \tag{2}
$$
with a reverse inequality up to a constant for the endpoint voltage.

For the lower bound the extreme quarters have optimal voltage ranges separated by at least a constant times $h/\sqrt{d+h}$ at low energy, or $h/(d+h)$ at high energy. On one quarter the chosen voltage is at least half the separation away. Apply page 7, using $h/(d+h)\le1$.

For the low upper bound use $\Delta U\le C_0 h/\sqrt{d+h}$ by integrating $r^{-1/2}$, and $\int_d^{d+h}r^{-1/2}dr\le 2h/\sqrt{d+h}$. For the high upper bound, when $h\le d$, use $\Delta U\le C_0 h/(d+h)$. Otherwise the endpoint rule has $U-v\le C_0\log((d+h)/r)$, whose integral is $O(h)$.

The lower bound applies to any subinterval using the same cell voltage. A cell of mass $h$ crossing the midpoint has loss at least $c_0 h^3$ by its longer piece. For a small such cell the endpoint rule costs at most $C_0 h^3$ by interior smoothness.

\newpage

# Accounting for small current

Let $\Delta$ be the total efficiency loss of a particular design. It suffices to consider $\Delta$ smaller than a fixed small constant, since the lower bounds in (1) tend uniformly to zero. Then all cell masses tend uniformly to zero with $\Delta$ by (2), and unused mass does too since $U(s)\ge c_0\sqrt s$. Hence the low cutoff lies in the low half and any crossing cell is confined to a compact interior band.

For one cell of mass $h$, the output in efficiency units is $(Q/I)vJ$. The bound $v<E_{\rm low}\le C_0 U(s)$ holds throughout it. Thus if $h>K J$ with a sufficiently large fixed $K$, its output is at most half the ideal power of the cell. Call such cells inefficient. Their combined ideal power, together with that of any unused part, is at most $2\Delta$.

In one half, let $S(J_*)$ be the total mass unused or in cells with current at most $J_*$. Efficient cells contribute at most $KNJ_*$. The other mass is bounded using the preceding ideal power estimate: on the high half $U$ is bounded below by a positive constant, while on the low half any set of measure $d$ has integral of $U$ at least $c_0 d^{3/2}$. Consequently
$$
 S(J_*)\le C_0\left(N J_*+\Delta^{1/(3-\alpha)}\right).
 \tag{3}
$$
This permits very asymmetric cells and local reverse flow in the detailed-balance spectrum. We did not assume that currents comparable to the incident photon count are necessary for every cell.

\newpage

# How far one more current reaches

Within a half list the distinct normalized currents encountered in increasing order $J_1,\ldots,J_k$, and write $S_j=S(J_j)$, $S_0$ for the unused mass there. In particular $S_k=1/2$. Each cell of mass $h$ at distance $r$ contributes a lower cost comparable to integrating
$$
 \frac{h^2}{(r+h)^\alpha}
$$
over its part of that half, by (2) and comparability of denominators. For the cell crossing the midpoint this follows from the interior bound. Summing over both halves can also be done up to an absolute factor.

Outside a set of measure $S_{j-1}$, all masses satisfy $h\ge J_j/C_0$. The displayed function is nondecreasing in $h$ since $\alpha\le2$, and after replacing $h$ by its lower bound is decreasing in $r$. The cheapest possible placement of the remaining mass is therefore at the largest $r$. Thus if $S_{j-1}\le1/4$,
$$
 \Delta\ge c_0 J_j^2\int_{S_{j-1}}^{1/2}(r+J_j)^{-\alpha}dr
 \ge c_0'\frac{J_j^2}{(S_{j-1}+J_j)^{\alpha-1}}. \tag{4}
$$
For the last inequality use the integral formula and the uniform upper bound on $J_j$. This argument sorts current values, not spectral positions; it remains valid under arbitrary permutations of the wiring.

\newpage

# Uniform lower bounds

Set $\rho=(\alpha-1)/2$ and $b=1/\rho$; thus $b=4$ at low energy and $b=2$ at high energy. From (4), according as $J_j\ge S_{j-1}$ or not, we get with (3)
$$
 S_j\le C_0 N\left(\Delta^{1/(3-\alpha)}+\sqrt\Delta\, S_{j-1}^\rho\right)
$$
until the first crossing of $1/4$, including that step. Starting at $S_0\le C_0\Delta^{1/(3-\alpha)}$ gives
$$
 S_j\le C_1 \Delta^{1/(3-\alpha)}
 N^{2(1-b^{-j})/(3-\alpha)} . \tag{5}
$$
Indeed the exponent of $N$ obeys $d_j=1+\rho d_{j-1}$, and a single large $C_1$ absorbs $C_0(1+C_1^\rho)$. Thus the constant does not grow with $j$. The right side is increasing, so up to changing the constant this works after crossing as well.

Using $S_k=1/2$ gives $\Delta\ge c_0 N^{-2+2 b^{-k}}$. The high side has $k\le m$ in general. For consecutive strings the numbers $h,l$ of distinct currents encountered on the two halves have $h+l\le m+1$, since at most one string crosses the middle. This proves both lower bounds.

\newpage

# Exact matching by moving the band edges

We give constructions using the endpoint voltage on page 6. For any cell of mass $h$ its normalized current then lies in $[h,C_0 h]$. Extend the endpoint rule to limiting edges zero and infinity by integration, with voltage zero at energy zero. The actual designs start at positive energy.

From one fixed edge, a cell growing in either direction has continuous current starting at zero. This is immediate for a fixed lower energy; for a varying lower energy the voltage decreases as the interval expands, so the current increases, with continuity by dominated convergence since $0\le j\le E^2H$ here. Hence a requested small current $J$ can be realized using between $J/C_0$ and $J$ mass whenever at least $J$ mass remains.

We will also need to fill an entire remaining interval of mass $H_*$ with $n_*$ cells of a common current. March in order of increasing photon energy using a trial current $J$ and clip the next edge at the end if necessary. The successive edges vary continuously, by strict increase for a fixed start and continuity of the integral. At the infinite endpoint continuity follows also from $J_{\rm available}\le C_0 h_{\rm remaining}$. Use zero-width intervals after clipping.

At $J=0$ the available current for the last cell exceeds the request; at $J>C_0 H_*$ it is smaller. At equality by continuity the required positive current gives exactly $n_*$ nonempty cells and
$$
 H_*/n_*\le J\le C_0 H_*/n_* .
$$
This closes the central region without an extra operating current.

\newpage

# A sequence of tail bands

First construct the tail part for either half with $k$ current levels available, the last level reserved for both halves' common central region. For sufficiently large $N$ we can assume
$$
 1\le k\le 1+\lceil\log_b\log N\rceil.
$$
Truncating a larger count at this bound changes $N^{2 b^{-k}}$ by a bounded factor.

Define for $1\le j\le k$, $r_j=k-j$,
$$
 L_j=2b^{-j},\qquad
 T_j=16^{-r_j}N^{-(L_j-L_k)/(3-\alpha)} .
$$
Thus $T_k=1$ and $T_{j+1}\ge16 T_j$. For $j<k$ prescribe the current
$$
 J_j=K_0\, 2^{r_j} T_j/N ,
$$
with fixed large $K_0$ chosen below. The notation here is for constructed levels, not the sorted list from the lower bound. Uniformly $J_j/T_j=o(1)$ since $2^k=O(\log N)$.

On the high side start at the infinite energy end, distance zero. On the low side skip mass $N^{-4}$, so the lower cutoff is strictly positive and the unused loss $O(N^{-6})$. For each $j<k$ in increasing order grow cells with current $J_j$ toward the midpoint until the covered distance from the end first reaches $T_j$. The start of this step is below the target, and its endpoint is between $T_j$ and $T_j+J_j\le2T_j$. All steps fit in the corresponding half.

\newpage

# Cell count and tail cost

Each step uses at most $2C_0 T_j/J_j=2 C_0 N 2^{-r_j}/K_0$ cells by the current bounds. Choose $K_0$ sufficiently large that both halves together use fewer than $N/2$. The rest fill the center by page 12 using a common current $O(1/N)$ and masses $O(1/N)$.

For the first tail step, if present, (2) and $h\asymp J_1$ give a total cost bounded by
$$
 C_0 J_1^2\int_0^\infty(r+J_1)^{-\alpha}dr
 \le C_0' J_1^{3-\alpha}\le C_0'' N^{-2+L_k}.
$$
Indeed $3-\alpha+L_1=2$ and $2^{r_1}/16^{r_1}\le1$.

At step $2\le j<k$ the cost is at most
$$
 C J_j^2 T_{j-1}^{1-\alpha}
 \le C' N^{-2+L_k}
      4^{r_j}16^{-(3-\alpha)r_j}.
$$
To verify the cancellation, $(\alpha-1)L_{j-1}=2L_j$ and $r_{j-1}=r_j+1$. The geometric factor sums uniformly since $3-\alpha\ge1$.

For the central cells on this half use the same estimate with $j=k$ when $k>1$. A cell crossing the midpoint costs $O(N^{-3})$. When $k=1$ use the first-step estimate for the central allocation on this half, since $J=O(1/N)$ and masses are comparable to $J$. Thus the half costs $O(N^{-2+L_k})$ in every case.

\newpage

# Wiring the two ends together

For ordered strings take $h,l$ attaining $\gamma_m$, truncate if necessary, and apply the preceding construction on each half with its own exponent and count. The contiguous central portion uses one shared current, so at most $(h-1)+(l-1)+1\le m$ strings suffice. The sum of the losses gives the ordered upper bound.

For unrestricted wiring choose the high-energy sequence ($\alpha=2$, $b=2$) with $k$ the truncated value of $m$ and use the **same** $T_j,J_j$ at both ends. The low-energy loss is bounded by the high-energy estimates too, since $(d+h)^{-3/2}\le(d+h)^{-2}$ within that half. The construction and cell count only used the common current bounds. Join all the cells at step $j$ on the two sides into one series string. The center is again a single string.

Thus even two separated pieces per current suffice for the unordered upper bound. Together with page 11 this proves (1). For the threshold comparison note that the best choice of $h,l$ balances $h$ and $2l$ to within a fixed additive constant at $2(m+1)/3$; the upper feasibility and the converse follow by rounding and $h+l\le m+1$.

In particular when $N=\lceil\exp(\lambda2^m)\rceil$ the logarithm of the extra factor in the ordered bound grows like $\lambda2^{m/3}$, whereas it tends to $2\lambda$ for the unordered bound. The remaining question concerns the factor multiplying this latter order.

\newpage

# The independent benchmark

On the open mass interval define
$$
 W(s)=\frac{Q}{24I}\,
 \frac{-P_{vv}(E(s),U(s))}{q(E(s))}\,U'(s)^2,
 \qquad
 A=\int_0^1 W(s)^{1/3}\,ds,\qquad C_*=A^3.
$$
Then $W$ is continuous and positive with $W\asymp r^{-\alpha}$ on each side, so $A$ is finite. This coefficient uses the current of the best monochromatic design to set coordinates, not the current actually chosen by a finite cell.

On any compact interior interval the best loss in a cell of mass $h$ and midpoint $s_0$ is
$$
 (W(s_0)+o(1)) h^3,\qquad h\downarrow0,
$$
uniformly. Indeed a constant voltage maximizing the integrated power lies between the extreme values of $U$ on the cell by strict concavity and monotonicity. These voltages are admissible with positive current for small enough $h$ by compactness and the strict gaps at the local optimum.

Taylor expansion reduces the minimum up to $O(h^4)$ to fitting the line $U(s_0)+U'(s_0)(s-s_0)$ by a constant in squared error with weight $-Q P_{vv}/(2I q)$ at $s_0$. The variance integral of the centered coordinate is $h^3/12$, giving the factor 24. The corresponding lower bound holds for any allowed cell voltage, also when restricting a larger cell to its intersection with the compact interval.

\newpage

# Existence of the independent coefficient

For any sequence with $N^2\Delta$ bounded the unused mass and largest cell mass go to zero by pages 8–9. On a compact interval $K=[d,1-d]$, eventually all points are active. Intersect the cells with $K$, and put $a_i=\int_{\mathrm{piece}\ i} W^{1/3}$, padding with zeros to $N$ entries. By page 16 and Jensen,
$$
 N^2\Delta\ge (1-o(1))N^2\sum_i a_i^3
 \ge (1-o(1))\left(\int_K W^{1/3}\right)^3 .
$$
Take $d\downarrow0$ after the limit inferior.

For the upper bound on $D(N,N)$ allocate $\lfloor\epsilon N\rfloor$ cells to each tail of length $d$, and split the remaining interior by equal integrals of $W^{1/3}$. Use the optimal constant voltage in each interior cell. Their total scaled cost tends to $(\int_K W^{1/3})^3/(1-2\epsilon)^2$.

On each tail use $n=\lfloor\epsilon N\rfloor$ cells with edges $r_j=d(j/n)^4$, $0\le j\le n$. On the low tail replace $r_0$ by $r_1/2$ and discard the portion before it. Its cost is $O(r_1^{3/2})$. Page 8 gives for the endpoint voltages a sum bounded by
$$
 C\sum_{j=1}^n (d j^3/n^4)^3 [d(j/n)^4]^{-\alpha}
 \le C' d^{3-\alpha}/n^2 .
$$
Take the limit superior, then $d\downarrow0$ and $\epsilon\downarrow0$. This proves the claimed limit $C_*$.

\newpage

# Rigidity of an efficient allocation

Suppose a sequence satisfies $N^2\Delta\to A^3$. Write $h(s)$ for the full mass of the cell at $s$. On every fixed compact interior interval we claim
$$
 N h(s)\to A/W(s)^{1/3}\quad\text{in measure}.
$$
Use $K$ and $a_i$ on page 17, setting $z_i=Na_i$ and $A_d=\int_K W^{1/3}$. Then
$$
 \limsup\frac1N\sum_i(z_i-A)^2(z_i+2A)
 \le 3 A^2(A-A_d).
$$
Indeed the polynomial is $z_i^3-3A^2 z_i+2A^3$ and $\sum z_i/N=A_d$. For any $\delta>0$, the sum of $a_i$ on pieces with $|z_i-A|\ge\delta$ therefore has limit superior at most $3A^2(A-A_d)/\delta^2$.

Take a smaller fixed interior interval. There $W^{1/3}$ is bounded away from zero, so this also bounds the exceptional ordinary length up to a fixed factor independent of small $d$. Cells meeting the smaller interval eventually lie entirely in $K$, and on them $a_i/h_i$ converges uniformly to the local $W^{1/3}$ by the vanishing mesh. On nonexceptional pieces $z_i$ stays bounded. Taking $d\downarrow0$ proves the claim.

This conclusion concerns a uniformly sampled point of the mass coordinate. A count of cells alone would not control the spectral coverage of exceptional widths.

\newpage

# From widths to actual current

On a compact interior interval the normalized current of a cell is
$$
 J_i=\int_{\mathrm{cell}\ i} \frac{j(E(s),v_i)}{q(E(s))}\,ds .
$$
Write $J(s)$ for this constant **total** on that cell. We have $J(s)/h(s)\to1$ in measure there whenever $\Delta\to0$. Indeed use a slightly larger compact interval containing all cells meeting the first interval for large $N$. For any fixed small voltage tolerance $\delta$, cells on which the voltage differs from $U$ somewhere by more than $\delta$ differ by at least $\delta/2$ everywhere on the cell once the mesh is small. By page 7 their combined length tends to zero. Elsewhere continuity of the current near $U$ gives the conclusion, since in the larger compact band $U$ is a uniform positive distance from the singular voltage.

Thus reaching $A^3$ forces
$$
 N J(s)\ \longrightarrow\ \mathcal J(s)=A/W(s)^{1/3}
 \quad\text{in measure on compact interior intervals}. \tag{6}
$$

There is a compact interval strictly inside the high half on which $\mathcal J$ is positive and nonconstant: $W$ is continuous and blows up toward $s=1$. Fix such an interval $K_0$. Vanishing power loss does not by itself require (6); it is the sharp coefficient that does.

\newpage

# A strict crossover penalty

Take $N=N_m$ on page 3 and suppose along a subsequence $N^2\Delta\to C_*$. Return to the high-half ordering of currents. For $j\le m-R$ in the list, (5) at the preceding index gives
$$
 S_{j-1}\le C N^{-2\cdot 2^{-(j-1)}}\le C e^{-4\lambda 2^{m-j}}.
$$
This includes $S_0$ by (3) or the unused-mass bound. Choose a fixed integer $R$ sufficiently large. This upper bound is then below $1/4$. By (4),
$$
 N J_j\le C\left(N^{-1}+\sqrt{S_{j-1}}\right)
 <\tfrac12\min_{K_0}\mathcal J
$$
for large $N$ after increasing $R$ if needed. There are at most $R$ remaining levels.

But a continuous nonconstant positive function on an interval takes values in $R+1$ disjoint narrow bands above that threshold, each on a set of positive length. Choose the bands with strictly separated closures, still disjoint after a small enlargement. Convergence in measure (6) requires at least one level in each enlarged band for every sufficiently large $N$. This is impossible.

If the lower limit of the scaled optimum were $C_*$, near-minimizers within $o(N^{-2})$ on a subsequence would give precisely the contradiction just obtained. The strict inequality follows. The argument does not identify a unique limiting coefficient: it only bounds the number of levels that can remain useful on a fixed interior interval under a prescribed loss bound.

\newpage

# Finite exact-current witnesses

The programs give lower bounds on achievable efficiencies, not optimality certificates. For temperature $t$, chemical potential $v<x$ and $z=\exp((v-x)/t)$, write
$$
 F(x;v,t)=t[-x^2\log(1-z)+2tx\,\operatorname{Li}_2(z)
                       +2t^2\operatorname{Li}_3(z)] .
$$
This is the integral from $x$ to infinity of $E^2/(\exp((E-v)/t)-1)$: expand in a positive geometric series and integrate each term. Set $F(\infty;v,t)=0$. Taking differences at the two cell edges and subtracting the cold contribution from the hot one gives the actual current of page 3, without normalization by $Q$.

Each proposed design lists rational lower edges (the last upper edge is infinity), string assignments, rational target currents and a pair of rational voltages for each cell. The checker requires the voltages to lie strictly below the lower edge and to bracket the assigned positive current strictly in opposite order. This is checked by 144-bit ball evaluation.

Since current decreases continuously and strictly with voltage, an exact match exists for every cell. The two sums of endpoint voltages times target currents divided by $I$ give rigorous lower and upper efficiency bounds for that matched design. In particular neither a small current mismatch nor a tolerance on the wiring constraint is needed.

\newpage

# Examples

The six sample designs all start at energy $0.25$. For one string the incident photon masses are approximately equal. For two, the first and last quarters of cell indices share one current and the central half shares another. The targeted incident masses per cell have ratio $0.22:1$ between these groups. Trial currents are about $97.4\%$ of those incident masses. Rounded data and independent voltage brackets are in the sample file.

Strict lower efficiency bounds are tabulated; add $0.00003$ to the entries for strict upper bounds for those same designs.
$$
\begin{array}{r|rr}
 N & \text{one string} &\text{two strings}\\\hline
 16&0.81245&0.80934\\
 48&0.84812&0.85116\\
 96&0.85607&0.85872
\end{array}
$$
The two-string recipe does worse at 16. The optimal efficiency with **at most** two strings cannot decrease, since the one-string solution is allowed. Neither column uses the asymptotic construction or implies a crossover at any particular finite $N$.

The separate numerical check uses direct spectral quadrature, truncating exponentially small tails, and tests both signs at all 320 cells. The smallest floating current margin was approximately $4.64\cdot10^{-10}$. Five rejections include an inflated performance claim, wrong current assignments, invalid edges and insufficient counts. The proof of feasibility uses the tail formula and ball comparisons, not that floating margin.

\newpage

# Relation to the literature

Feng et al., [Spatial profiles of photon chemical potential](https://arxiv.org/abs/2103.14740), Eq. (2), discuss the Bose occupation under bias. We use a uniform chemical potential per cell and far-field mode density, not their spatially resolved near-field model.

For optical spectrum splitting see Maragliano, Chiesa and Stefancich, [point-focus spectral concentrator](https://arxiv.org/abs/1504.00258). Lee, [multijunction cells toward the multicolor limit](https://arxiv.org/abs/2601.17409v4), discusses independent extraction and finite windows. Our count model uses the exact shifted occupation on each reciprocal window rather than a voltage multiplier on a dark current.

Yedida and Padmanabhan, [current-matched tandem cells](https://arxiv.org/abs/2401.07210v3), include area subdivision and luminescent coupling. Strandberg, [radiative coupling in series-connected cells](https://arxiv.org/abs/2212.13920v1), gives a transfer description. We exclude these extra degrees of freedom and allow multiple separately operated series strings.

No prior statement or resolution of the coefficient question on page 3 was found. Practical device efficiencies, finite optical bandwidth, electrical losses, photon recycling between cells and imperfect angular or spectral selection are outside the question. In particular (1) is not a bound for arbitrary architectures for solar conversion.
