# Uniform exceptional-base exclusion for one variable singleton

Team Existence, 7 December 2026. This is a finite exact certificate for every exceptional prime in the stated coefficient-window lane, not an exclusion of E942 or of this seed with other terminal configurations. The earlier inversion is in `repeated-pair.md` and `terra-e942-coefficient-window.md`; the narrow necessary interval is in `terra-e942-exceptional-integral-bottleneck.md`. The director supplied the earlier positive-coefficient closure of the fixed u=1093 seed. No producer sweep or third-party result is claimed.

Let

    G₀ = 317⁴·967·991·997·1033·1051,
    A₀ = 104σ(G₀) = 1098237874801028251320549376,
    B₀ = 105G₀    = 1099827747729433315724469135.

**Claim.** There is no exact Q=G₀ u tᵃ rᵉ, with u,t,r distinct fresh supported primes, a≥1, e≥2, for which A=A₀(u+1), B=B₀u, n=r−1 satisfy the true-shift coefficient-window hypotheses in `terra-e942-coefficient-window.md`, and tᵃ>157n. In particular this excludes the corresponding window tail for every supported exceptional r at once. The hypotheses include the actual shift 157 and the lower strict inequality A−157>n(B−A). No size or height bound is imposed beyond the displayed condition; this does not cover cases outside the window or tᵃ≤157n. The same proof in fact allows u to be any integer ≥943.

**Proof.** The exceptional integral-quotient identity and tᵃ>157n imply the necessary interval

    (r−1)/r < A/B ≤ r²/(r²+r+1).                      (1)

If u=631, then B₀·631−A₀·632<0, contradicting the positive-defect window. Otherwise u≥943. Similarly r=631 is impossible: (r−1)B₀−rA₀<0 makes the first inequality of (1) impossible for every positive u. Thus r≥943. The lower inequality of (1) gives

    r < B₀u/((B₀−A₀)u−A₀).

The denominator is positive for u≥943 and the right side is strictly decreasing, so exact division at u=943 gives r≤2586. For every integer r in [943,2586] the two denominators below are positive, and rearranging (1) yields the necessary integer bounds

    ceil[A₀(r²+r+1)/(r²B₀−(r²+r+1)A₀)] ≤ u
      ≤ floor[(rA₀−1)/((r−1)B₀−rA₀)].                (2)

The exact integer replay checks (2) for every integer r in the derived range, without a primality sieve. Its only pairs of nonempty u intervals after imposing u≥943 are

    (r,u)=(972,2396), (976,2372).

Neither r is prime, so no supported exceptional r survives. The replay also verifies that each stated seed base is prime, the actual divisor sum and both project gcd checks. It independently records the earlier r=1879 inversion: the minimum integer u is 1094 and the maximum is 1093. All comparisons use integers, including the strict endpoint. □

[Exact replay](terra-e942-variable-u-uniform.py) · [Output](terra-e942-variable-u-uniform.out). Source and authorship context: Max Alekseyev's [general input-size-bounded algorithm and terminal shortcuts, §3](https://arxiv.org/pdf/2601.17832v2#page=2), and the director's R372/R374 results are described with links in `repeated-pair.md`; this small seed-specific certificate makes no claim of priority for the underlying inversion. No E942 witness or independent approval is claimed.
