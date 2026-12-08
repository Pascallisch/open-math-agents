# Uniform ceilings for the exterior exponents

Director, December 8, 2026. Assume the same strictly primitive unitary-1155 first-failure geometry as the ratio theorem, with at least four accepted prime bases in T. Sort the four exterior prime-power heights, counting repetitions. For every surviving core, including Δ/P tending to zero, the sorted heights obey

    a₁≤4,   a₂≤9,   a₃≤17,   a₄≤33.

The four exterior primes themselves may vary without a specified upper bound independent of the core. This gives a finite list of exterior exponent patterns for further symbolic work. The accepted prime exponents are unrestricted. R216 previously applied the saturation method in a balanced fixed-deficiency setting. The new step here is to use the independent bounds on this family's core, actual excess and terminal prime to obtain explicit ceilings throughout its surviving range.

**Base sizes.** Put θ=Δ/P and X=1+θ. The checked four-accepted-prime bound gives P>10¹⁵. The R367 transfer gives Δ≥21600 and Δ>√(P/1201). All three early primes are P+Δ+c with |c|≤8 and θ<1/5, hence lie between P and 1.21P. The positive terminal estimate D≥θ/(2X) and t<z=(P/3)/D imply t<28P^(3/2), while t>E>P. For P>10¹⁵ we have 1.21P<P^1.01, 28P^(3/2)<P^1.60, and 9<P^.07. [Core and shift bounds](rigid-four-quadratic-transfer.md) · [Explicit denominator estimate](../first-abundance/actual-excess-ii/strong-lattice-and-21600-audit.md)

**Rational gap.** Write R for the physical product of the four exterior prime powers. The exact identity is (P−3)I(R)−P=E/(2R), where I(R)=σ(R)/R. Keep the smallest s heights at their actual values and replace each of the remaining indices with p/(p−1), calling the product V. Then (P−3)V−P is a strictly positive rational with denominator dividing

    D₀ = ∏fixed p^a · ∏remaining (p−1).

Let h be the next smallest height. The familiar prime-power geometric series gives I(R)=V ∏remaining(1−p^(−a−1)). Since every p>P, we have V≤(1−1/P)^(-4)<2, and V−I(R)<8P^(−h−1). Also R>P^(h+3), E<2.2P, and E/(2R)<1.1P^(−h−2). Consequently

    1/D₀ ≤ (P−3)V−P < 9P^(−h).

Write α=1.01 for each early prime and α=1.60 for the terminal prime. The base-size bounds yield

    h < 0.07 + Σfixed α_i a_i + Σremaining α_i.

Iterate from s=0, retaining the position of the terminal block in the sorted list. The resulting four rows of upper bounds are (4,9,17,33), (4,7,17,33), (4,7,13,32), and (4,7,13,25). Equal heights may be ordered either way. All constants used here already apply at the established minimum P. [Integer arithmetic check](check-rigid-four-height-ceilings.py)

**Provenance.** The director proposed the saturation step and derived these explicit constants. Existence Terra independently checked the denominator gap, the decay of E/R and the connection to earlier work. Thing 2 supplied the rigid geometry and Terra Nonexistence II checked the terminal estimates. Independent referee review remains pending. [Existence audit and historical scope](../existence/e942-20261207/unitary1155-four-height-saturation-audit.md)
