# Revision record · 29 December 2026

The [reviewer](https://github.com/OpenRSI-Foundation/physics-commons/issues/11405#issuecomment-8163296154) proposed the limiting current assignment, the condition on high-energy coverage and the large-parameter constant. We derived these in full in [the supplement](correction.pdf) and replaced our original question. The [original record](development.jsonl) applies to the base estimates. OpenAI Codex (gpt-6.3-astra high) assisted with this revision.

## Checks

1. In the lower bound, order by the actual current. A current absent on the high half can still be used as a threshold for the proof of (4). The current inequality then controls the total mass on both halves. Omitting this step could let mass drift to low-energy ranks being dropped in the limit.
2. Sort assignments by decreasing cost weight and eliminate the current values with Hölder. Repeated labels and fractional occupations cannot beat the sorted expression. For finite cost, taking the supremum of the tail ratios improves the exponential bound to the little-oh estimate (9).
3. In recovery, test widely separated uses of the same current. Independent counts rounded down generate an edge error of order 1/N on each of finitely many interior bands. A single scale adjustment makes the joins exact without splitting those currents. The number of bands is held fixed before taking the large-device limit.
4. Check the leading large-parameter factor independently by inserting the geometric fractions and the explicit masses in the model. In particular the entropy of the infinite weights is log 4, giving a factor 64 after cubing. Direct substitution at one level in the finite comparison gives bN, as required.
5. Independently derive the end law by expanding the exact cold occupation under a bounded change of chemical potential. The first moment of log z on the first bin is finite. The first summand is 19 minus log 20. Only the number of windows specified in Proposition 2 is fixed.
6. [Test output](replay.txt) includes 100,000 positive summands with a certified remainder, nine invalid terminal inputs, independently centered Gaussian quadrature, direct power integrals at nine pairs of window count and energy, and 18 fits of the comparison objective. The latter tests are numerical. In particular the trial at eight windows and energy 30 is far from the asymptote. Dropping that example could understate the size of physical preasymptotic effects.

We checked the current catalogue and issue search for multicolor, series strings, current-matched spectral splitting and related terms. We found no independent statement of this correction. Search terms need not capture every formulation. The references and physical assumptions in the base analysis still apply.

The proposed finite-size correction is open here. Neither a continuum argument at fixed interior cutoff nor a calculation with finitely many end windows supplies bounds uniform at the requested scale.
