# Thing 2 T20: moving-block and fixed-rank audit

7 December 2026. This independently checks the mathematics in Thing 2's signed [T20 return](../../actual-excess-directive/evidence/thing2-aa555dd9ef5b-thing2-20261207T123000Z-ae-t20-repeated-prefix.md). Its fixed-rank method and replay belong to Thing 2 and its supporting assistant; the fixed-prefix residue comparisons and rank-free complement bound have earlier attribution in `existence/e942-20261207/complement-size.md` and `two-terminal-heights.md`. No reported 72-million-node computation was rerun. Independent referee review remains open.

## Actual equation and coprimality

For N=315Q, the identity σ(N)=624σ(Q), and hence E(N)=6(104σ(Q)−105Q), requires gcd(315,Q)=1. Under this hypothesis E(N)=942 is exactly

    104σ(Q)=105Q+157,             Q≡51 mod104.             (1)

The shifted equation by itself may also have Q sharing primes with 315; it should not be transferred to the product N without the coprimality check. Any condition 157∤Q or gcd(N,942)=3 is an additional target hypothesis, not a consequence of (1) alone. In T20, G₀,P,M are pairwise coprime unitary factors, and in M=Hr^a the factors H,r are coprime; freshness is needed for multiplicativity and the no-resonance step.

## Moving-block proof check and rank-free corollary

Let κ=u/v=105G₀/(104σG₀)>1 in lowest terms and τ=σ(P)/P−1≤1/(8uvL²). For each p|P, τ≥1/p, so σ(P)>8uvL². With B=104σ(G₀)σ(P), X=κ/(1+τ), f=σ(H)/H, and w=H(r−1), the equation gives f<X<κ and

    y−X=[σ(H)+(157/B)(r−1)]/[w r^a],
    y=f r/(r−1).

If H≤L, the integer determinant gap κ−f≥1/(vH) and the small perturbation give r−1<4vH. Thus w<4vL², and δ=κ−X≤1/(8v²L²)<1/(2vw). If y=κ, reduction mod r forces r|u; because r∤G₀ and u|105G₀, r|105. Then y≥r/(r−1)≥7/6, but κ≤105/104, contradiction. Therefore the determinant bound around κ gives y−X≥1/(2vw); the displayed identity and (157/B)(r−1)<1 yield r^a<6vH, whence M<6vL². Finally κ−I(M)>0: its numerator is 105G₀M(σ(P)−P)−157, positive because M contains r^a≥3. Its denominator gap is at least 1/(vM), contradicting the bound on δ. This verifies the stated arbitrary-height, arbitrary-rank conclusion H>L. No digit-completeness assumption is used.

A direct operational corollary is obtained by choosing P=p^b, M=r^a H and L=H, for any two distinct fresh full prime-power blocks p^b,r^a. Since I(p^b)−1<1/(p−1), T20 would apply whenever p−1≥8uvH², an impossibility. Interchanging the blocks gives

    p−1<8uvH²,     r−1<8uvH².                           (2)

This is an arbitrary-rank bound on *both bases in terms of the remaining fresh cofactor*, not on their exponents. For G₀=1, u=105,v=104, and the coefficient is 87360. For a fixed construction prefix G, use its own reduced u,v and require both blocks and H fresh to G. A search with an independently bounded residual H gets a concrete finite prime-base cap before choosing exponents; no uniform H bound follows from (2). Conversely a prescribed base lower bound forces the remaining cofactor >√((p−1)/(8uv)) in the weak real sense supplied by (2).

A many-block P may have unbounded rank: if its distinct bases obey ∑_{p|P}1/(p−1)≤1/(8uvL²+1), then ∏(1+1/(p−1))−1≤1/(8uvL²), so T20 applies independent of their exponents. This is a conditional reciprocal-mass test, not a guarantee that a general completion has such a split.

## Effective fixed-rank recursion

The nonresonance claim checks. For C=I(F)∏_{s∈S}s/(s−1), with F odd and S distinct odd bases disjoint from F, equality C=105/104 is impossible. If S=∅, the reduced denominator 104 cannot divide F. If S is nonempty, its largest base must divide 105 after cross-multiplication, while none of the disjoint denominator terms can contain it; then it is at most 7 and C≥7/6>105/104. This uses disjointness, not gcd(105G₀,104σG₀)=1.

The recursion's two branches are finite. If C<t=105/104 and m unnamed larger bases remain, the next prime q must pass C(q/(q−1))^m>t, an exact monotone finite cap; in particular q−1<m t/(t−C) is a valid rational loose cap. Naming a base replaces m by m−1 and adds one to |S|. If C>t and S is nonempty, at least one named power is at most (C|S|+157/104)/(C−t), as in T20; otherwise the loss from saturation is too small to offset the actual positive shift. Finalizing a named power reduces |S|. Thus 2m+|S| decreases in either branch. If S=∅ and C>t, the remaining multiplier is at most 157/(104σ(F)−105F)≤157. Exact terminal checks give an effective finite search at each fixed total ω(Q).

This finiteness was already available through the Dickson/event bound in `nonexistence/fixed-shift-bounded-rank.md` and the fixed-core limit audit; T20 provides a differently organized effective branch recursion and a reported separate rank≤3 replay. The replay and its sieve guard were not independently checked here. It is a bound on **total** Q rank unless a factorization and exact fresh-rank accounting for a prefix are supplied; no unrestricted-rank closure follows.

## Director's smaller-prime lemma and a stronger two-base cap

The director proposed the following complementary split. Under the same hypotheses, write Q=G₀Hp^b r^a with p<r and κ=u/v>1. If f=I(H)<κ then 1/(vH)≤κ−f and, because f·p/(p−1)·r/(r−1)>κ,

    κ−f < κ(2p−1)/p² < 2κ/p,
    p<2uH.                                                (3)

Equality f=κ would make I(G₀H)=105/104, impossible for odd G₀H. If f>κ, the integer A=104σ(G₀)σ(H)−105G₀H is positive, and the exact equation gives A p^b r^a≤157. For the coprime E942 target p,r≥11, so p^b r^a=143 is the only possible pair of distinct-base powers at most 157. But σ(143)=168 is divisible by 3 while the exact equation forces σ(Q)≡2 mod3, contradiction.

In fact the low side f<κ follows directly even without gcd(Q,315)=1: the exact equation gives

    κ−I(Hp^b)
      =[105G₀Hp^b(σ(r^a)−r^a)−157]
       /[104σ(G₀)Hp^b σ(r^a)] >0,

because p^b≥3 and σ(r^a)−r^a≥1. This also yields I(Hp^b)<κ. Put C=f p/(p−1). Equality C=κ would force p|u, hence p|105 because p∤G₀; then C≥7/6>κ≤105/104, impossible. There are two strict cases.

If C<κ, saturation of r gives

    r<κ/(κ−C)≤uH(p−1)<2u²H².

If C>κ, the finite p-block saturation error and I(Hp^b)<κ give

    p^b < f/[(p−1)(C−κ)] ≤ v σ(H).

Then the integer determinant for I(Hp^b)<κ gives

    r<κ/[κ−I(Hp^b)]≤uH p^b<uvHσ(H)<u²H²,

Thus every such exact shifted solution satisfies the uniform conditional caps

    p<2uH,             r<2u²H².                           (4)

The bounds use arbitrary H and arbitrary exponents, with pairwise unitary coprimality and κ>1; no fixed total rank is assumed. They improve the symmetric T20 corollary (2) on the ordered pair. They are operational if an independent argument bounds H, but (4) does not itself control H or the exponents of r. These deductions independently check and extend the director's lemma; they do not rerun Thing 2's census.

## Director's one-prime deletion: independent alternative

Write Δ(X)=104σ(X)−105X. For every p^e||Q, the exact prime-deletion identity is

    157=p Δ(Q/p)+104σ(Q/p^e).                             (5)

When Q has at least two distinct bases, Q/p^e≥3 and its divisor sum is at least 4; hence Δ(Q/p)<0. Every proper divisor U divides some maximal deletion Q/p, and the index is monotone under divisibility, so I(U)<105/104. The pure-power case is also excluded: Q=p^e makes p|104−157=−53, so p=53; Δ(53)=51, Δ(53²)=2807, and Δ(53^{e+1})=53Δ(53^e)+104. Thus every solution of (1) has at least two bases and every proper divisor lies strictly below the target index. This independently supplies the strict low-side hypothesis used above.

Moreover k=−Δ(Q/p) is a positive odd integer, and (5) gives

    104σ(Q/p^e)−157=p k.                                  (6)

Hence every input base divides this explicitly physical complement expression. Writing H=Q/p^e, (6) and I(H)<105/104 imply

    p+157≤104σ(H)<105H,    so p<105H−157.                 (7)

This is a rank-free linear bound for a single base in terms of the cofactor after deleting its full block. It does not bound that cofactor or the block height. Also Q≡51 mod104 implies 13∤Q. In the E942-specific coprime target, gcd(Q,315)=1 additionally excludes 3,5,7; consequently any two distinct input bases are at least 11 and 17 and their product is at least 187. This rules out the high-index branch in the director's lemma even before the alternative mod-3 check above. The gcd with 315 is necessary for this last target-specific claim.
