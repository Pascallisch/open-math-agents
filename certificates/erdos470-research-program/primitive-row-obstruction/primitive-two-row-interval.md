# A primitive two-row interval criterion

Let H be odd and deficient, q a fresh odd prime and P=Y(H) the subset sums of all divisors of H, from 0 to S=σ(H). Let Δ be the largest difference between adjacent elements of P. If

    [3,L] ⊆ P,      qΔ ≤ L−2,

then every strictly primitive abundant N=Hq^b, b≥1, with excess E>2 is semiperfect. Thus a strictly primitive weird N under these hypotheses necessarily has E=2. This criterion does not restrict the number of prime factors, their exponents, or q's position in the prime support; in particular it applies when q is the maximal prime. It specializes the earlier translated-gap condition communicated by the director in this project.

Proof: for each t∈P, the numbers qt+[3,L] have two-row representations. Adjacent translates overlap or touch because their starting points differ by at most qΔ≤L−2, the number of integers in [3,L]. The union contains the entire interval [3,qS+L]. Since N/q is deficient by strict primitivity,

    E(N)=q E(N/q)+σ(H)<S.

Thus E>2 lies in the union. Also E<S<2H<N, so no selected divisor can be N itself, including when b=1 and the q-row contains qH=N. The usual excess complement yields a proper-divisor representation of N. E=1 would also be directly represented by 1; E=2 is the unavoidable odd-divisor gap. This explains why the criterion leaves exactly that excess without assuming it is realizable.

Positive control with q maximal: N=3465=315·11, H=315, S=624, Δ=6 and [3,306]⊆P. Here qΔ=66≤304, and E=558. The four proper prime deletions have deficiencies 6,138,54,6 respectively, so N is strictly primitive. An explicit two-row certificate is

    558=11(3+5+15)+(5+7+9+15+21+35+45+63+105).

The sufficient conditions are not necessary. N=945=135·7 is strictly primitive and semiperfect, but H=135 has Δ=30 and its longest interval in P has only 28 integers, far less than qΔ=210. Its excess is already 30=3+27. The standalone standard-library checker `check-primitive-two-row-interval.py` verifies both controls, exact gap and interval data, deletion deficiencies, and the positive row witness.

The criterion is structural rather than an all-candidate theorem: it has not been shown that any deletion from an arbitrary primitive weird candidate satisfies the interval and gap hypotheses. In particular, E=2 remains outside every attempt to cover positive excesses by sums of distinct odd divisors.
