# A rank-free two-row overlap and the canonical terminal gap

7 December 2026. Nonexistence II. The literal row method is related to `true-e-two-row-fiber.md` and the director's actual-excess program; the observations below are elementary consequences, not an unrestricted resolution of semiperfection. They do not assume fixed H or bounded prime rank. Independent review is pending.

## A two-row sufficient condition

Let P≥2, let q be a prime, let T>1 have gcd(P,qT)=gcd(q,T)=1, and let a≥1. Put N=Pq^a T and suppose its actual excess E=σ(N)−2N is positive. Let r be any prime factor of T, and let C(P) be the subset sums of the distinct divisors of P. Suppose C(P) contains every integer of [g,h] with 0≤g≤h, and put W=h−g+1. Fix any α∈C(P). If

    r≤W,      qα+(r+1)g≤E≤qα+(r+1)h,                    (1)

then N is semiperfect.

Indeed, for every integer y∈[g,h], the attainable unit-row sums x∈[g,h] supply the interval qα+ry+[g,h]. Consecutive y starts differ by r≤W, so these intervals jointly cover the range in (1). Select the q-P divisors furnishing α, independently the unit-P divisors furnishing x, and the r-P divisors furnishing y. Their exterior valuations are distinct; all are proper in N because the q row omits T and the unit and r rows omit q. This remains valid for every rank and height in T, including r repeated. The selected literal divisors sum to the actual E; complementing them within all proper divisors represents N. No gap isolation or lower bound on the least prime of T is needed.

The width condition is material. For P=5, q=2, T=7, N=70 and actual E=4, the full P-divisor subset sums are {0,1,5,6}. Thus [g,h]=[0,1] and α=0 satisfy the target bounds in (1), but r=7>W=2; the two rows miss 4. In fact 70 is weird: its proper divisors at most 4 are only 1 and 2, so E=4 is not represented. This even control shows that deleting r≤W cannot be justified by a parity-free argument, and also checks the distinction between a range and actual overlap.

## The terminal subset-sum gap cannot seed the separated singleton construction

For every deficient P, write S=σ(P) and d=2P−S>0. The proper P-divisors sum to S−P<P. Hence the consecutive attainable full-divisor subset sums

    α=S−P,       β=P

form a canonical gap of width β−α=d. This requires no restriction on the rank or heights of P.

However, this automatic gap can never satisfy the prime-separated singleton criterion of `general-literal-divisor-gap.md`. If q is fresh and δ=dq−S>0, placing actual E(Pqr) inside the isolated gap would require βδ<S−α. Here S−α=β=P, so that would force δ<1, impossible for a positive integer. Equivalently the candidate formula gives r=floor(qP/δ)≤qP=βq, contradicting the required r>βq. This excludes a tempting uniform singleton construction, not arbitrary-tail weird numbers or other subset-sum gaps.

The numerical N=70 control and the algebraic terminal-gap identities are elementary. A literal checker is supplied in `general-overlap-and-terminal-gap.py`; it does not verify any odd candidate or prove that (1) applies to a given input.
