# Output-lcm transfer with growing rank: independent audit

7 December 2026. The director proposed this arbitrary-height transfer. It uses Nonexistence I's previously checked fixed-rank effective deficiency gap and the known omitted-input/output CRT framework; this note checks scope and supplies an elementary explicit, very large rank threshold. No actual E=2 input is claimed.

Let N=∏_(i=1)^h p_i^{a_i} be odd strictly primitive abundant, with p₁<⋯<p_h and E=σ(N)−2N>0. Let S_i=σ(p_i^{a_i}) and L=lcm_i S_i. For fixed j<h, omit one digit of each of the first j input valuations and the complete p* block of any other prime p*. Put B=∏_(i≤j)p_i, M=N/p*^{a_*}, C=M/B. Assume

    L | 2N+2,          C | σ(N)−2.                           (1)

Then gcd(C,L)=1. Indeed C is odd and divides N; any prime dividing C and L would divide both N and 2N+2, impossible. Since L|σ(N), (1) implies L|(E−2), while C|(E−2) follows from C|N. Thus CL|(E−2). The strict deletion bound gives 0<E<σ(M)<2M=2CB. If L>2B, then 2 and E lie strictly inside one period of length CL, so E=2. There is no additional dyadic equality hypothesis. The p* block is fully omitted, whereas for each of the j others only one prime digit is omitted; all remaining input powers are included in C.

If a₁,…,a_j≤A for fixed A, the same proof omits those j full blocks by taking B=∏_(i≤j)p_i^{a_i}. In both forms (1) consists of exact local checks; this is not a claim that they are automatic.

## Why L dominates any fixed power of h

For a fixed divisor t of L and a given height a, the strictly increasing function p↦1+p+⋯+p^a permits at most one input base p satisfying σ(p^a)=t. Also a≤log₃t≤log₃L. Hence

    h≤τ(L) log₃L.                                            (2)

For a completely explicit elementary estimate, let s be any positive integer and set C_s=(2s)^(2^(s+1)). Then τ(x)≤C_s x^(1/s) for every positive integer x. To verify this, the factor (e+1)/r^(e/s) is at most 1 for r≥2^s. For smaller prime r it is at most ∑_(e≥0)(e+1)2^(−e/s)=(1−2^(−1/s))^(−2)≤(2s)^2, and there are fewer than 2^s such primes. Also log₃L≤s L^(1/s), so (2) yields

    h≤s C_s L^(2/s).                                        (3)

This proves L exceeds every fixed power of h as h→∞, uniformly in input heights.

For i≥1, let P_i=∏_(r≤i)p_r^{a_r}. The previously proved Team Nonexistence gap for a deficient odd i-block prefix is

    2−I(P_i) ≥ g_i=[2^(i+3)(i+1)]^(−4^i).

For i<h, every P_i is deficient. The reciprocal tail and Bernoulli give

    (1−1/(p_(i+1)+1))^(h−i)
        ≤ I(P_i)/I(N) < 1−g_i/2,
    p_(i+1)+1 < 2(h−i)/g_i.

For i=0 use I(P₀)=1 to get p₁+1<2h. Thus, for fixed j, with D_j=2^j∏_(i=1)^(j−1)g_i^(−1),

    ∏_(i≤j)p_i < D_j h^j.                                  (4)

The bound is on bases, not full prime powers. If each selected a_i≤A, their full product is <D_j^A h^(Aj).

## Explicit sufficient rank

For the one-digit claim take A=1. For full blocks use any fixed A≥1. Define n=Aj, s=2(n+1), K=sC_s, and D_j as in (4). For

    h≥j+1  and  h>2D_j^A K^(n+1),                           (5)

(3) gives L≥(h/K)^(n+1)>2D_j^A h^n, strictly exceeding twice the omitted product. Thus (1) forces E=2 at every rank meeting (5). This bound is intentionally enormous but fully explicit, elementary after the cited fixed-rank gap, and independent of all other prime sizes and heights. In the one-digit formulation A=1 is only a bookkeeping parameter; no height assumption is imposed on any input block.

The internal manuscript `nonexistence/exact-excess-overlap.md` already combines output-product lcms, selected input moduli and deletion bounds, but its t=1 test includes an additional dyadic-valuation condition. The present specialization uses full L|2N+2 without that condition, and derives an automatic growing-rank supply of omittable input digits. This is a scope comparison, not a priority claim.

## Bounded targets and deterministic output preselection

The director's further refinement allows a target 0<e≤h^d with fixed d≥0, and 0<e≤2M. Let J be the product of one digit of each of the first fixed j bases, M=N/p*^{a_*}, C=M/J, and suppose C|σ(N)−e. If E≠e, then E−e=CZ for a nonzero integer Z, with |Z|<2J because 0<E<2M and 0<e≤2M.

For every passing output S_i|2N+e, one has S_i|e|Z|. Indeed S_i|σ(N), so S_i|CZ. Put g=gcd(S_i,C). Since g divides C|N and S_i|2N+e, it divides e directly. Also S_i/g|Z, since it is coprime to C/g. Thus S_i|eZ. Consequently the number of passing blocks is at most

    τ(e|Z|) log₃(e|Z|) = h^{o(1)},

because e|Z|<2eJ<2D_j h^(j+d), and each prescribed output value occurs for at most log₃ of that value many input blocks. The elementary divisor bound above proves the o(1) exponent uniformly. In particular a wrong bounded target forces all but a vanishing fraction of the singleton-output tests to fail. This does not assert that any wrong target satisfying the retained input tests exists.

For deterministic preselection, let X=2D_j h^(j+d), choose a fixed integer t>j+d and choose β with (j+d)/t<β<1. At any stage with current output lcm m≤X, an index is exceptional if S_i/gcd(S_i,m)≤h^β. Such an output has the form uv with u|m and v≤h^β, and is at most Xh^β. Thus the number of exceptional indices is at most

    τ(m)⌊h^β⌋ log₃(Xh^β) = h^{β+o(1)},

uniformly over m≤X. Pick a nonexceptional index until either the lcm already exceeds X or t choices are made; each nonexceptional choice multiplies the lcm by more than h^β, so at most t choices suffice. The same bound, applied at each of t positions, shows that all but an o(1) fraction of distinct ordered t-tuples have output lcm>X; symmetry gives the corresponding unordered statement. The preselection is deterministic once the input outputs are known and does not use the target's value. Since every passing output of a wrong target divides e|Z|<X, any such preselected tuple rules out that wrong target when all its tests pass. The constants are fixed with j,d,t, and this is a rank-asymptotic result rather than a small-rank exclusion.

## GCD refinement for large targets

The director observed that the preceding h^{o(1)} and sparsification conclusions depend only on gcd(C,e), not on the size of e. Preserve the same retained condition C|σ(N)−e and put

    U=gcd(C,σ(N))=gcd(C,e),      E−e=CZ.

For every output S_i|σ(N), the test S_i|2N+e is equivalent to S_i|CZ, and hence exactly equivalent to

    S_i/gcd(S_i,C) | Z.                                      (6)

This equivalence includes Z=0, the true target, when every output test passes. For a passing output, g_i=gcd(S_i,C) divides U and S_i/g_i divides Z; therefore S_i|U|Z|. If E≠e and 0<e≤2M, the earlier deletion argument still gives 0<|Z|<2J. Thus every estimate in the preceding subsection remains valid with U replacing e, under the weaker assumption gcd(C,e)≤h^d. In particular e may grow anywhere in the deletion window when gcd(N,e)=1. The divisor-count estimate is applied only for Z≠0; no finite divisor count is assigned to zero. This refinement and its exact equivalence were proposed by the director and independently checked here.
