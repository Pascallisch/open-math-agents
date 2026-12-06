# Audit: small-prime prefix descent

Let N be odd weird with sufficiently large excess E, and let A(T) be the product of the full N-prime powers at primes <T. Assume T is large, T≤2U(E), and

    A(T)≥8E(log T)².

The following checks the stated consequence, using the previously audited local dense-shell center. It does not require N/q* to be deficient or exclude abundance concentrated at the smallest bases.

Put L_T=C log T log log T, with C sufficiently large. If a shell [x,2x), L_T≤x≤T/2, had at least x/log²x supported prime bases, the whole actual prime-power shell P₀ divides A(T), since its bases are <T. The local center has g≪x³log³x loglogx. Here x≤T/2≤U(E), so the previously fixed U(E) constant makes g≤E. Also

    log P₀≥(x/log²x)log x=x/log x≥11 log T

for large T after enlarging C, so P₀≥T¹⁰. Thus s₀≥P₀/(2log²x) and the initial center width is much greater than T g: g is at most a fixed multiple of T³log³T loglogT. Fuse the remaining prime-power rows in A(T)/P₀; all their bases are <T. The resulting upper endpoint is at least

    (A(T)/P₀)(s₀−g) ≥ A(T)/(4log²T) ≥ 2E > E.

The lower endpoint is g≤E. Every represented coin retains a proper P₀-divisor part, so it is proper in N. This contradicts weirdness. Therefore all those shells are sparse.

Cover [L_T,T) using shells beginning L_T,2L_T,… as long as the start is ≤T/2, plus [T/2,T). The final intervals may overlap; they cannot leave a gap. The reciprocal mass of supported bases in this range is O(1/log L_T)=O(1/loglog T). The difference between log I(r^a) and 1/r sums to O(1/L_T), so

    log I(A(T))−log I(A(L_T)) = O(1/loglog T).

This conclusion is conditional on the prefix-size hypothesis at that particular T. If the prefix is smaller, no descent conclusion follows from this argument.

## Reusing one large prime-power anchor

Suppose a fixed factor Q=q^a|N and a starting T₀ satisfy

    q<T₀≤2U(E),      Q≥8E(log T₀)².

Let T_{j+1}=C log T_j loglog T_j. Every application with T_j>q retains Q in A(T_j), and T_j≤T₀ keeps the same size inequality valid. The descent can be repeated only through the last j with T_j>q; once the next threshold is ≤q, Q no longer guarantees the next prefix bound.

For q→∞, the cumulative logarithmic-index loss through this finite usable chain is O(1/loglog q), uniformly in the number of steps. Indeed, with w_j=loglog T_j, the relation T_{j+1}=C log T_j loglog T_j implies w_{j+1}≤w_j/2 for all sufficiently large w_j. Summing the individual O(1/w_j) losses backwards is then dominated by a geometric series of size O(1/w_last), and w_last≥loglog q.

The anchor assumption is substantial: if q≥2U(E), or if Q is not at least 8E(log T₀)² for a suitable T₀>q, this reuse gives no conclusion. This is a conditional index descent, not an unrestricted proof or an assertion that such an anchor exists.

## Least-prime power corollary

Let E→∞ and let p be the least prime divisor of odd weird N, with p→∞. If p<U(E) and

    p^{v_p(N)}≥8E[log(2U(E))]²,

start the preceding iteration at T₀=2U(E) with q=p. Stop at the first threshold ≤p. The final prefix is 1 because no N-prime lies below p, and the total logarithmic index below 2U(E) is O(1/loglog p)=o(1). If p≥U(E), the index below U(E) is already 1. In either case the prime-power saturation above U(E) must supply at least log 2−o(1), and Mertens gives

    E≤q_max^{3/2+o(1)}.

No polynomial-spread hypothesis is used. This is conditional on the stated least-prime power size in the p<U(E) case and does not assert that such a power exists.

## Fixed-anchor compactness, with exact index control

Let q₀ be a fixed odd prime dividing each N_j, with E_j→∞, and let L_j=L(E_j) be the R241 lower-band threshold. Suppose

    q₀^{v_{q₀}(N_j)} ≥ 8E_j(log L_j)²,
    q_max(N_j) ≤ E_j^{1/3+o(1)}.

Because the prime power divides N_j, E_j/N_j≤1/[8(log L_j)²]→0. Thus I(N_j)→2 even without a primitive-crossing hypothesis, and the q₀ exponent tends to infinity.

Fix large K with F(K)=C log K loglog K>q₀. Starting at T₀=L_j, iterate the prefix descent until the first T_m≤K. For large j, T₀>K. Each preceding T_i>K>q₀ contains the fixed anchor, and the final threshold T_m=F(T_{m−1})>F(K)>q₀ still contains it. The loss from T₀ down to T_m is O(1/loglog K), uniformly in j. Therefore the reciprocal mass of N_j-primes in [K,L_j) is O(1/loglog K). The R241 forbidden band gives o(1) mass from L_j to U(E_j); Mertens and q_max≤E_j^{1/3+o(1)} give o(1) above U(E_j). Thus

    lim_{K→∞} limsup_{j→∞} Σ_{r|N_j, r>K} 1/r = 0.

Taking a diagonal subsequence, each prime exponent converges in {0,1,2,…,∞}. The reciprocal tightness controls the logarithmic tails of the index, so the limiting Euler product equals 2; the q₀ factor is saturated.

This limiting support cannot be finite. If it were, let r be the largest prime with limiting exponent ∞. Clearing denominators from the finite product equality

    ∏_{s saturated} s/(s−1) · ∏_{t finite} σ(t^{e_t})/t^{e_t} = 2

would put a factor r on the left, whereas the right contains only saturated factors s−1<r, powers of distinct finite-support primes t≠r, and 2. None is divisible by the odd prime r. Hence infinitely many fixed primes must persist in the diagonal limit. This is a compactness constraint, not a contradiction.

If the N_j are additionally strictly primitive abundant, then every fixed finite divisor of the limiting exponent data is strictly deficient: it divides all sufficiently late N_j properly. That extra assertion is not made for general nonprimitive weird N_j.

## Small-or-smooth compression without an anchor

The R242 final subsection checks under its stated scope: N_j are strictly primitive abundant odd weird, E_j→∞ and q_max≤E_j^{1/3+o(1)}. If q_max did not tend to infinity, a subsequence would use one finite prime alphabet. Its exponent vectors would form an infinite antichain, since coordinatewise increase would place an abundant N_i properly inside N_j; Dickson's lemma rules this out. The deficient q_max direction then gives E/N<2/q_max=o(1).

The forbidden middle band and Mertens' upper bound on primes above U_E show that the log-index outside A(L_E) is o(1), including when that tail is empty. Hence I(A(L_E))→2. For any K(E)→∞ with K(E)≤L_E, repeatedly apply the one-step descent while T>K(E) and A(T) is bulky. Every applied T tends to infinity, and the total log-index loss is O(1/loglog K(E))=o(1). Stop either at a nonbulky A(T), whose size is <8E(log T)²≤8E(log L_E)², or at T≤K(E), whose prime bases are all <K(E).

If the selected prefix is N itself, replace it by N/q_max. Its size and base cutoff only decrease. Its index differs by a factor at most 1+1/q_max, so it still tends to 2; strict primitivity makes it deficient. Otherwise the selected prefix is already a proper deficient divisor. The result is therefore the stated small-or-smooth near-abundant divisor. It does not establish a bound on the smooth alternative and does not apply without the stated primitivity and q_max conditions.
