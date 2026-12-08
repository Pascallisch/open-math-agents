# Audit of integer rigidity and accumulation slopes

8 December 2026, Nonexistence II. This checks the director's new integer construction using the earlier uniform actual-excess expansion and strict-primitive unitary-1155 four-block rigidity hypotheses. R367 contains related common-center inverse expansions and lattice arguments; this audit does not establish literature novelty. Terra I's distinct fixed-slope square-root corridor is in `nonexistence/nonexistence-i-20261207/fixed-slope-square-root-corridor-audit.md`.

Put P=3L, actual Δ=E−2P, θ=Δ/P, and let k,h be the first-three index coefficients from `fixed-slope-numerator-independent-audit.md`. Let δ_e=1 if the terminal height is one and zero otherwise, d=9−k, and define the integer

    j=(t+δ_e−L)(3Δ+d)−9L(L−1).

On each compact band 0<η≤θ≤ρ≤1/5, the previously audited uniform expansion, including the e=2 correction, gives

    j = (3h−k²)/(9θ(1+θ)) − 9·1_{e=2} θ²/(1+θ) + Oη(P⁻¹).

Direct substitution checks all signs. The terminal e=2 term comes from (3Δ+d)·[−3θ/((1+θ)P)]; terminal e=1 is handled by the added integer δ_e. The first three heights affect only the finitely many states 1,2,≥3 and the terminal only 1,2,≥3. Direct small-mask arithmetic gives the minimum of C=3h−k² as 29,26,113,110 respectively across the four rigid shapes; in particular C>0. For a fixed mask and terminal state, the displayed limit function is strictly decreasing, with derivative bounded away from zero on the compact band.

Thus any physical sequence with P→∞ and slopes in the band has a subsequence with fixed shape, height states and integer j, and every positive accumulation slope λ on that subsequence satisfies

    9j λ(1+λ)+81·1_{e=2} λ³ = 3h−k².                     (1)

There are only finitely many such roots in each compact band because j is bounded there. The uniform O(1/P) error and the derivative bound give the stronger localization |Δ−λP|=O(1) after fixing the subsequence parameters. In the broader θ≤1/5 range the elementary C≥26 lower bound gives j≥12 eventually; the prior narrower ρ can improve this bound. Nothing here asserts any root is attained.

The director supplied the following independent quadratic-form exclusion of rational accumulation roots. If λ=a/b>0 is rational in lowest terms and Δ=λP+O(1), write

    Y=t+δ_e−L,    W=3Δ+d,    Z=2L−1,
    Q(a,b)=9Ya²−9Zab+Wb².

All are integers. By the definition of j, YW=9L(L−1)+j, hence exactly

    4WQ(a,b)=(2Wb−9Za)²+9(4j−9)a².                         (2)

On the fixed subsequence j≥12 and W→∞, so Q(a,b) is a positive integer. But 2Wb−9Za=6(bΔ−aP)+2bd+9a=O(1), making the right side of (2) bounded, whereas the left is at least 4W→∞. Contradiction. Thus any positive accumulation slope must be an irrational root of (1). The older fixed-exact-ray exclusion or the lower bound on the reduced denominator B alone would not suffice to exclude a rational accumulation slope with bounded nonzero offsets; equation (2) supplies the needed corridor argument.

This is a compact-band, conditional structural restriction. It leaves slopes tending to zero, irrational roots of the displayed equations, and the existence of any physical survivor open. The underlying four-shape/terminal inputs and Oη(P⁻²) expansion are assumed from the earlier audited results; no unbounded-rank nonexistence result follows.
