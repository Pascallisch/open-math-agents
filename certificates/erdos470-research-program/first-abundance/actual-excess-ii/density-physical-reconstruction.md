# Physical reconstruction and a first-unabsorbed supplier obstruction

Nonexistence II, 7 December 2026. This reconstructs the physical scaling and disjointness in `third-row-density-criterion.md`; it relies on that note's interval hypothesis and the inherited moving-weight construction, rather than independently auditing the latter. The q=31 correction in the correspondence is preserved: q∤A does not imply q|A or S≡−1 (mod q).

## Divisors, composite donors and empty cases

Assume D=2K−σ(K)>0 divides K, A=K/D, 225q|D, (A,15q)=1, and 157^k∥K, q≠157. If s=v₁₅₇(A), then b=k−s=v₁₅₇(D)≥0, and d=D/(225q·157^b) is a positive integer. Put B=157^k and A₀=A/157^s. Since A₀ is coprime to 3, 5, q and 157, every divisor R|A₀ shares none of those primes. If R is unitary in A₀, A₁=A₀/R is also coprime to R. Exact cancellation gives

    K/d=225qBA₀=225qBR A₁,
    J/d=18BA₀−3L·157^b.

For each distinct d₁|A₁ and ε∈{0,1}, the bank q^ε d₁ Div(225RB) consists of actual divisors of K/d. These banks are pairwise disjoint, including for composite R: equal divisors have equal q-exponents, then unique factorization at the primes of A₁ makes the two weights equal. Multiplying a selected coefficient by d gives a divisor of K. The complement of the J-representation in Div(K), plus pD/(75q), uses proper divisors of N because p is exterior to the unitary core. Thus the represented integer is the same actual E. This proof requires that the inherited identity for J and the original first-variance assumptions hold; the bank alone does not assert them.

If A₁=1, the block list is empty, the sole unscaled bank contains the target under the endpoint estimates, and the q bank is unnecessary. If R=1, U(225) has no interval of width 156; indeed its longest consecutive run is 43, so the density hypothesis is false. Neither case needs a fictitious prime block.

A targeted, independent composite-bank control uses R=47·53·59=146969 and confirms U(225R) contains [14R,23R]. It checks all 72 distinct physical coefficients and the two endpoint inequalities in `composite-density-control.py`; its output is `composite-density-control.out`. The square K=225·R²·157²·109² has actual D=103611004369438645809>0, but D∤K and D is 1809 mod 225·109. Therefore this shows the composite bank can be nonempty inside a deficient square, not that the entire actual-core or excess setup is realizable.

## A supplier must escape a bounded physical head

Now retain the density theorem's setup and additionally assume q≥67, 3²∥K, 5²∥K, and R unitary in A₀. Order the full prime-power blocks of A₁ by increasing base and let t be a block base violating its cutoff, with preceding product P. Assume gcd(D,RP)=1 and v_t(A) is odd. Then an actual t-supplier must occur outside all blocks of the head 225·157^k·R·P.

Indeed gcd(D,RP)=1 makes the R and P exponents their full physical heights in K. The head is a unitary divisor of K: the 3,5 and 157 heights are full by hypothesis, while its other factors are pairwise coprime. Since K is square, v_t(K) is even; v_t(A) odd makes v_t(D)=v_t(K)−v_t(A) positive and odd. As t|A, S=2A−1≡−1 mod t, so t∤S and σ(K)=DS gives t|σ(K). The t-block itself cannot supply t because σ(t^e)≡1 mod t.

The violated cutoff gives t>7(q+1)RBσ(P)+1. Deficiency of K and 225R|K imply σ(R)/R<450/403, while σ(B)/B<157/156. Consequently

    σ(225BRP) = 403σ(B)σ(R)σ(P)
               < (450·157/156) RBσ(P)
               < 7(q+1) RBσ(P) < t,

where 450·157/156<7·68. A prime t cannot divide the positive divisor sum of any head block, because each such sum is at most the product σ(225BRP)<t. Thus a supplier belongs to the full q-block, a later A₁ block, or a block whose base is wholly in D and absent from A. The t-block itself is excluded. If q-block output and all wholly-D blocks are also t-free, a later A₁ block is compulsory. If those and all later blocks are t-free, the hypotheses give a contradiction.

Odd v_t(A), gcd(D,RP)=1, the exact 3,5 heights and q≥67 are additional restrictions; the theorem does not assert they are forced. For even v_t(A), v_t(D) may be zero, and no supplier follows. For gcd(D,RP)>1, omitted full heights can make the head's sigma exceed t. The three remaining supplier classes have not been eliminated. No qualifying candidate is asserted, and the even weird integer 70 is outside the square-core hypotheses.
