# Independent audit: rank-106 low-band bridge

This verifies the recovered-prefix late-escape situation, not arbitrary rank-106 odd weird candidates. Assume W≥140289176831443395, W odd divisible by 105, s(W)=W−210, L=s−183=W−393, and P(W) contains [0,s−92] except possibly H={2,14,17,70,73,85,88,91}. Let the 106 remaining distinct fresh primes be p₁<⋯<p₁₀₆, with q=p₁>L, S=p₁₀₁ and R=p₁₀₂. Assume the previously established actual-excess alternative 2W−302<E<F<W²/200.

Abundance implies Σ1/p_i>105/W. Since the first 101 primes exceed W−393 and the last five are at least R,

    105/W < 101/(W−393)+5/R,
    R/W < 5(W−393)/(4W−41265) < 1251/1000.

Hence δ=R−q satisfies 3δ<L. Every p_i is coprime to 210. The 101 primes in [q,S] force d=S−q≥393: otherwise they lie in at most 393 consecutive integers, of which at most 96 are 210-units by two-period counting. An exact 210-wheel replay actually gives minimum 101-unit span 432, and δ>d. This stronger numerical fact is optional.

Define χ(j)=1_{j∈H}. For 0≤j≤s−92, the disjoint old proper rows and q,R rows yield

    I_j=[qj+δχ(j)+92, Rj−δχ(j)+s−92].

The spacing proof is in `deterministic-low-band-audit.md`; it uses 3δ≤L. Add the full proper-divisor coin W. For j=1, χ(1)=0 and δ≥393, so I₁ and W+I₁ join to J₁. For all j≥3, χ(j)≤1 and δ(j−2χ(j))≥δ≥393, so I_j and W+I_j join to J_j. Since R−L<W, the consecutive J_j, j≥3, join.

The j=2 exception is bridged using the independent S row. Write I=[92,s−92]. The successive intervals

    J₁,   I+(q+R),   I+(S+R),   I+(q+R+W),   J₃

all join. The middle two shift differences are respectively d≤L and W−d≤L; d≥393 proves the latter and R<1.251W proves the former. The first join follows q≤W+L, and the last follows 2q≤R+W+L; both are strict under the same size bounds. All four row types consist of proper divisors of the final N; when shifting by W the full W coin is separate from the proper-W row. They are used as alternative representations, so individual bridge intervals need not be selected simultaneously.

Thus proper subset sums cover from q+92 through R(s−92)−δχ(s−92)+s−92+W, which exceeds W²/200. The previously proved actual-excess lower bound gives E>2W−302>q+92; the established upper E<F<W²/200 puts E inside the band. Complementation represents N, contradicting weirdness. Earlier q≤L repair, the reduction to D=210, and the E/F bounds remain separate hypotheses/results; this audit does not reprove the unrestricted seed cases or claim the whole Erdős problem solved.

`python -BI rank106-low-band-audit.py` checks the rational endpoint bounds, the stronger finite wheel counts, and both a tight-spread and wide-spread synthetic interval bridge. The synthetic values verify interval arithmetic and are not asserted to come from actual divisor-sum prefixes.
