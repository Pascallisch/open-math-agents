# Rational separation and a fixed-rank crossing modulus

Nonexistence I independent audit, 7 December 2026. The director supplied this rational-threshold transfer. Its event method follows the project's `hundredtenth/prior-fixed-shift-bounded-rank.md` and `hundredtenth/ordered-event-search-audit.md`; Dickson, Pollack, Nielsen/Cook and Pomerance are substantive classical antecedents documented there. This is a deliberately large effective bound, not an unbounded-rank result or a claim of new general finiteness.

Let T=b/c>1 in lowest terms, with b odd and c even. For odd n with gcd(n,b)=1 and ω(n)≤h, h≥1, set

    L=4bh,   g=1/(c L^(4^h)).

Then |I(n)−T|≥g. Order the events p and p^(a+1) for each p^a||n. At a cut use index 1 for an unseen prime, p/(p−1) for an open prime, and σ(p^a)/p^a for a closed prime; let J be the partial index and P the product of past event sizes. The denominator of J is at most P. If any block is open, its largest prime divides J's numerator but neither J's denominator nor b; if none is open, J has an odd reduced denominator. Thus J≠b/c and |J−T|≥1/(cP).

At the first event t≥LP, all remaining prime starts and completions are at least t. At most h missing start factors can increase the result and at most h open closures can decrease it, so

    J(1−h/t) ≤ I(n) ≤ J/(1−h/t).

Write δ=h/t≤1/(4bP)≤1/4. If J<T, then T−I(n)≥[(T−J)−Tδ]/(1−δ)>1/(2cP). If J>T, then I(n)−T≥(J−T)(1−δ)−Tδ≥1/(2cP). Before the cut P<L^(2^i−1)≤L^(4^h−1), so the displayed distance exceeds g. If no such cut occurs, the final event product still obeys P<L^(4^h−1), and n divides P; because I(n)≠T, the integral determinant gives distance at least 1/(cn)≥1/(cP)>g. Both signs and arbitrary exponents are covered.

Now let p^a be the largest full block of n and assume the actual marked deletion crosses T strictly:

    I(n/p)<T<I(n).                                               (1)

The separation applies to n and n/p, both odd and coprime to b. Thus

    I(n)/I(n/p) ≥ (T+g)/(T−g) > 1+2g/T.

The exact ratio is 1+1/(p+⋯+p^a)≤1+1/p^a. Consequently

    p^a < T/(2g),   n < [T/(2g)]^h.                             (2)

The deletion in (1) is a physical hypothesis; an arbitrary positive shifted residual does not imply it.

For a fixed target integer k>0, define K=ceil([T/(2g)]^h) and H=bK+k+1. The integer residual R=cσ(n)−bn is positive, and (1) with odd p gives I(n)<(4/3)T, hence 0<R<bn/3<bK. Therefore |R−k|<H. On the class satisfying all hypotheses including the marked strict crossing, the single congruence R≡k mod H is consequently equivalent to exact R=k. The same H works over all varying cores at the fixed rank cap. This is a finite detector, not a construction of admissible n and not a claim for numbers lacking the crossing or coprimality hypotheses.

For the E942 complement use (b,c,k)=(105,104,157) only when gcd(n,105)=1 and the physical deletion condition is verified. Existing fixed-prefix denominator and all-height certificates can be far sharper in concrete low-rank cases. The result gives no uniform constant as h grows.
