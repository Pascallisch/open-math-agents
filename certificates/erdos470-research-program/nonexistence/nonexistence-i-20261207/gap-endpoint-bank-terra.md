# Forced small-divisor bank at exact gap endpoints

Terra Nonexistence I, 7 December 2026. This is a rank- and height-free consequence of the director's endpoint question in the intrinsic-gap setting of `gap-core-structural-terra.md`. It is not an exclusion of any unknown core; independent review pending. No general claim is made about priority of the elementary endpoint observation.

Let P be any positive integer, d>0, and α<β=α+d consecutive attainable subset sums of its full distinct divisors. Define

    B=∑_{t|P, t<d} t.

Every representation of α must use **every** divisor t<d: if such a t were missing, adding it would produce an attained sum strictly between α and β. Every representation of β must use **no** divisor t<d: if such a t occurred, deleting it would produce a sum strictly between α and β. Therefore α≥B and, using only divisors of P at least d, both α−B and β are attainable. This is stronger than the existence of particular endpoint representations: it holds for each one individually. It requires neither deficiency nor oddness.

In the deficient-core construction d=2P−σ(P)>0, the additional viable-gap requirement α<P−d is equivalent to β<P. Thus β is represented entirely by proper divisors of P in [d,β], while every α representation contains the entire small bank. Any viable (q,r) candidate must consequently satisfy

    (δ+1)B+δd < σ(P),     δ=dq−σ(P)≥2,

because βδ<σ(P)−α, α≥B and β=α+d. In the odd P, odd q construction, δ=dq−σ(P) is even because d≡σ(P) (mod 2), so δ≥2 and 3α+2d<σ(P), in particular 3B+2d<σ(P). This condition permits arbitrary prime rank and heights; it is a necessary size test, not a proof that such a physical gap exists or fails.

There is a separate multiplicative restriction if d|P and P is odd: d is odd and σ(P)=2P−d is odd, so P must be a square. In this case d divides the actual E of every N=Pqr, and every number of core bases and every even core height remains possible. If d∤P, the square conclusion is unavailable.

## Exact countercontrols

* P=15 has σ(P)=24, d=6 and the central attainable gap (9,15). Its small divisors are 1,3,5, with bank B=9≥d. The endpoint 9 uses all of them and 15 uses none. Thus B≥d alone does not preclude an actual deficiency-width gap. Here α=P−d, so the separate noncentral requirement is essential.
* P=9 has σ(P)=13, d=5 and the central gap (4,9). The small bank {1,3} does **not** represent every integer in [0,B]=[0,4] (it misses 2). Hence one cannot assume the small-bank sums form an interval.
* The abstract distinct coin set {1,5,7,17} has total 30=2·17−4 and a genuine low gap (1,5) of width d=4, with α=1<17−4. It obeys the endpoint bank rule, but 5 and 7 are not divisors of 17. Thus the mass equation and endpoint forcing alone cannot prove that all such gaps are central; a proof would have to use actual divisor structure. This coin control is not an integer-divisor example.

All controls are direct exact computations. They do not settle whether an odd deficient P can have a noncentral deficiency-width gap satisfying the additional inequalities needed for the two-prime construction.
