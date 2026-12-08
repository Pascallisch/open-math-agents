# Reduced offset denominator and accepted-output supply

Terra Nonexistence I, 8 December 2026. This independently checks the director's lattice/gcd consequence, conditional on the proposed **uniform one-sided** terminal expansion. It uses the same actual E, deficiency-six core P and four exterior blocks; it is not an independent proof of that expansion or a general nonexistence theorem. The director's fixed-slope expansion was independently checked on compact slope intervals by Nonexistence II in `first-abundance/actual-excess-ii/fixed-slope-numerator-independent-audit.md`. Earlier R367's `threehundredsixtyseventh/uniform-cubic-offset.md` established a different lattice expansion and, in its stronger two-hole G-core scope, a sharper quadratic lower bound on the offset. Broad priority and external review remain open.

Suppose in the stated rigid four-block setting Δ=E−2P>0, x=P+Δ, and the director's terminal approximation has

    F=Px/(3Δ)+(P²k−9Px)/(9Δ²)−1_{e=1},
    0<t−F≤C P²/Δ³,                                      (1)

with one absolute C uniform across the stated shapes and heights. Here t is the actual integer terminal prime. Put g=gcd(P,Δ), A=Δ/g and B=P/g. Then gcd(A,B)=1 and a direct expansion gives

    9A²F=3AgB(A+B)+B²k−9B(A+B)−9A²·1_{e=1}∈ℤ.       (2)

The strict positivity in (1) matters: it says even an integral F is strictly below t. Hence t−F is a positive multiple of 1/(9A²), giving

    B²≥Δ/(9C),   so B≥√Δ/(3√C).                         (3)

This is the director's √Δ conclusion. With P=3L and Δ=6h, L odd, one has g=3gcd(L,h), hence

    B=L/gcd(L,h) ≥L/h=2P/Δ.                             (4)

The inequality is exact for h>0 and uses no asymptotics. Combining (3) and (4) by the geometric mean yields the **stronger** conditional bound

    B≥(2P/(9C))^(1/3).                                  (5)

In particular the cubic-gap lower bound Δ≫P^(1/3) would give the weaker corollary B≫P^(1/6), but is not needed for (5) once (1) is uniform. For bounded Δ, (4) alone is even stronger. The case Δ=0 is outside the definition of A and is separately excluded only under the cited earlier hypotheses.

## Same-excess output deficit

With σ(P)=2P−6, write K=L−1 and let R denote the full physical exterior. The exact identity is E/6=Kσ(R)−LR. Because E=2P+Δ, reduction mod L gives

    σ(R)≡−h (mod L),
    B=L/gcd(L,σ(R))
     =∏_{p^e||L} p^(e−min(e,v_p(σ(R)))).                 (6)

Thus (5) says that the *aggregate exact accepted-output valuation shortfall* has size ≫P^(1/3) on the same N. In particular full divisibility L|σ(R) is impossible when the lower bound exceeds 1. This does not imply that any base p|L is entirely absent from σ(R): a shared prime may be supplied at smaller valuation. Nor does it give an individual large missing prime when accepted rank is unbounded. Different supplier contributions can overlap and must not be multiplied as independent budgets.

## Analytical dependency

The previous Terra II audit explicitly proves the positive next coefficient and uniform error on fixed compact slope ranges η≤Δ/P≤ρ, with η>0; it leaves Δ/P→0 to separate uniform error analysis. It does not by itself prove (1) uniformly as Δ→∞ throughout the whole shrinking-slope region. The arithmetic deductions (2)–(6) are valid once (1) is established, but promoting (5) as an unconditional four-block theorem requires that missing uniform proof. R367's prior expansion and quadratic offset bound apply in its own two-hole G-core lane; the present denominator/output formulation is different, and an exhaustive priority comparison has not been made.
