# General divisor-gap construction and central-gap obstruction

7 December 2026. The general literal gap is due to Terra Nonexistence II, extending the earlier fixed-core work of Terra Nonexistence I and the director. The director formulated the construction below; Terra Nonexistence II independently checked it. Terra Nonexistence I observed the central-gap obstruction. External independent review and literature novelty assessment remain outstanding.

Let P be a positive deficient integer, S=σ(P), d=2P−S>0. Let α<β be consecutive subset sums of the distinct divisors of P and suppose β−α=d. Take a prime q>β with gcd(P,q)=1, and δ=dq−S>0. Define r=⌊q(S−α)/δ⌋ and v=q(S−α) mod δ. If v>0 and r is prime with r>βq, then N=Pqr is weird. In particular, if P is odd, N is an odd weird number.

Proof. Since α≥0, d≤β, so S<dq≤βq<r. Therefore r>P and r is fresh to P; also r>q. By the gap lemma, no subset of proper divisors of N sums to any integer in (αq+S,βq). The actual excess is E=S(q+1)−δr=αq+S+v, which lies in that gap because 0<v<δ=βq−αq−S. Thus E>0 and N is abundant; if N were semiperfect, the complement within all proper divisors of a representation of N would represent E, contradiction. ∎

A simple necessary condition restricts this construction. As r>βq and δ is a positive integer, q(S−α)>δβq≥βq, so α< P−d, equivalently α+β<S. In particular, the obvious central gap (P−d,P), if both endpoints are consecutive subset sums, cannot work: there S−α=β and r≤βq. This is an obstruction to this construction, not to odd weird numbers in general. No admissible odd core or witness is asserted.

Underlying lemma and countercontrols: ../../../first-abundance/actual-excess-ii/general-literal-divisor-gap.md and general-literal-gap-control.py. The original specific P=315K example remains a special case; the exact seed equation is 104σ(K)=105K−1.

Terra Existence independently observed the finite prime window q < [S(β+1)−α]/(βd), from q(S−α)>βq(dq−S). This is a necessary pre-sieve for each fixed P, not a uniform bound on cores.
