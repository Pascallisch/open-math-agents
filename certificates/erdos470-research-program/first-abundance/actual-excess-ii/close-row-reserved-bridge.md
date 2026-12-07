# A reserved close-row bridge for the actual excess

7 December 2026. Nonexistence II. This is a small rank-free overlap criterion extending `rank-free-row-cube.md`: it can apply when neither exterior prime is small enough to append to the initial center. It is not a proof that an arbitrary odd primitive input admits the necessary reserve. Independent review is pending.

Let N=PU, gcd(P,U)=1, P,U>1, and let distinct primes q<r divide U. Let d|P. Suppose full-divisor subsets of P attain every integer in [g,h], of width W=h−g+1. Reserve a fixed set D of distinct proper N-divisors, disjoint from every divisor of P and from qd and rd, and put K=Σ_{v∈D}v. If

    d(r−q)≤W,

then every integer in

    [K+qd+g, K+rd+h]                                       (1)

is a sum of distinct proper divisors of N. If the actual positive excess E(N)=σ(N)−2N lies in (1), N is semiperfect.

Indeed the unit-P subset center with the fixed reserve and qd gives [K+qd+g,K+qd+h]; the alternative using rd gives [K+rd+g,K+rd+h]. Their starts differ by at most W, so they overlap or meet. The divisors qd and rd are proper because each omits the other exterior prime, even if d=P. Their valuations keep them separate from the unit row, and D was explicitly reserved outside both possibilities. Complementing an actual-E representation within all proper divisors gives a representation of N. No restriction on the rank or heights of U is used. The condition may hold when qd and rd both exceed W; it depends on their difference. It does not imply a suitable reserve D exists for a given E.

For an odd strictly primitive control, take N=1575=9·175, P=9, q=5, r=7, d=1 and D={63}. The full P-divisor subsets include [3,4], W=2, and d(r−q)=2, although q,r>W. The fixed divisor 63 is proper and distinct from 1,3,9,5,7. The actual E=74 is the upper endpoint of [71,74] and has literal representation 74=63+7+3+1. All three maximal deletions are deficient. This is a semiperfect control, not a weird example or a general existence theorem.

Run `python first-abundance/actual-excess-ii/close-row-reserved-bridge-control.py` from research-race for the control; it passed. The general argument does not depend on a search.
