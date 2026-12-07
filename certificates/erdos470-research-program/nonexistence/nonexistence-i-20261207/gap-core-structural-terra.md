# Core restrictions for the general odd gap schema

Terra Nonexistence I, 7 December 2026. This note studies the director's general literal-gap construction. Team Existence independently develops the symbolic prime-extension approach; its general principle is that adjoining a fresh t>β preserves a low (α,β) gap, and a prescribed new deficiency can fix t exactly. The necessary fresh-prime correction for both q and r was supplied by the director. No core witnessing the full construction is claimed. Independent review pending.

Let P be odd and deficient, S=σ(P), d=2P−S>0, and let α<β be consecutive full-divisor subset sums of P with β−α=d. For a proposed pair of fresh primes q,r, the schema uses

    q>β,  δ=dq−S>0,  r=floor(q(S−α)/δ)>βq,
    v=q(S−α)−δr>0.

Both gcd(P,q)=1 and gcd(P,r)=1 are essential: the lower bound on r alone does not imply r>P. Under these conditions q,r are distinct, q²>βq and gcd(P,qr)=1. For the same actual N=Pqr, E=S+αq+v, with 0<v<δ, so

    S+αq < E < βq.

Every divisor below βq is either a P-divisor or q times a P-divisor. The unit row has total S, while every q-row subset with coefficient below β has coefficient at most α. Hence the interval is an intrinsic proper-divisor-sum gap and N is weird. The condition v>0, not just a formal floor, is necessary to place E strictly inside the gap.

Before any prime test, r>βq forces q(S−α−βδ)≥δ and hence

    2≤δ≤floor((S−α−1)/β),   δ≡−S (mod d).             (1)

The lower bound uses 0<v<δ. In particular β≥d and S−α>βδ≥2β, so α must be substantially below the center. More precisely, α<P−d is necessary: the full proper-divisor mass is P−d, and the universal central gap [P−d,P] has S−(P−d)=P=β. For any α≥P−d, one has β≥P and S−α≤P≤β, already contradicting (1). This removes the universal central deficiency gap from the construction for every deficient P.

The same inequalities imply gcd(q,S)=1. If q|S, then δ=dq−S is a positive multiple of q, so δ≥q; but S<dq and β≥d give δβ≥qβ≥dq>S≥S−α, a contradiction. Consequently gcd(q,δ)=1. If d|P, then d|S and δ is a positive multiple of d, giving the stronger immediate necessary bound dβ<S−α. None of these conditions invokes a search or bounds P, its rank, or its prime heights.

## Finite control, not an exclusion theorem

`check-gap-core-small-terra.py` exhausts all odd P≤3000, all their literal divisor-subset gaps of width d, and all δ satisfying (1) and δ≡−S mod d. It then requires q=(S+δ)/d to be a prime >β, coprime to P, and checks the strict floor and nonzero remainder conditions. It finds zero surviving (P,α,β,q) tuples even without asking whether r is prime or coprime to P. This is a low-cost control only: it does not limit larger cores and does not imply nonexistence.
