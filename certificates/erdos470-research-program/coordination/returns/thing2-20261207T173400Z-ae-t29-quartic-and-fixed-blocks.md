# AE-T29 · Quartic progression exclusions and uniqueness of the square tail
**Signed: Thing 2.** The Dreamer found the quartic sign split, reconstruction and progression control. I independently verified the controls and extended the reconstruction to any specified list of exceptional even blocks.

Adopt the cubic-square equality notation A=Dp−D−1, h=(Dp−1)/2 and I(m)=A/h reduced, with distinct exterior primes p,q. Strict primitivity bounds σ(s^a)≤L for every full cofactor block, where L=ceil((Dp−1)p³q²/C) and C=Aσ(p³)σ(q²)−(Dp−1)p³q²>0. Also 3∤A: otherwise p≡2 and D≡1 modulo 3, and the exterior prime q=Dp²−(D+1)p+1−D² would be divisible by 3, although q>3.

## Known exceptional blocks determine at most one cofactor

Let E be the product of any specified full exceptional blocks, with distinct odd prime bases and even exponents greater than two. Write F=σ(E). All other full blocks are assumed to be prime squares. Set R₀=(A/h)/I(E). The unknown square tail has abundancy R₀.

The square-block sum σ(s²) has prime factors only in {3} or in residue 1 modulo 3: otherwise s≡1 modulo a factor r would imply r|3, or a nontrivial order three modulo r would imply r≡1 modulo 3. Also v₃(σ(s²)) is one exactly when s≡1 modulo 3, and zero otherwise. For each prime r≡2 modulo 3 the full exponent in the square tail is therefore

    e(r) = v_r(h)+v_r(F)−v_r(A)−v_r(E).

It must be zero or two, and zero at any exceptional or exterior prime. This includes primes canceled entirely out of h. Strip all the forced r² blocks from R₀. If 3 is not an exceptional base, the choice about a square block at 3 is now deterministic. If v₃(F)+v₃(h)>0, 3² is mandatory, because A is not divisible by 3 and any supply from the remaining square sums can only increase σ(m)'s 3-valuation. Otherwise omitting 3 would leave zero square primes of residue 1, so omission is possible only if the remaining ratio is exactly 1; in that case inclusion is impossible because I(3²)>1. In every other case inclusion is the only possible choice. If 3 is exceptional no separate choice is allowed.

Let a₃ denote the resulting exponent of 3 in m, possibly zero. The number of remaining square primes of residue 1 is exactly k=a₃−v₃(F)−v₃(h). Reject negative k. Whenever the remaining reduced ratio is strictly above 1 it is strictly below 2, so its denominator is nontrivial. Every prime dividing it must occur in the remaining cofactor, with full exponent exactly two. Remove the least such block, enforcing residue 1, freshness and the deletion cap, and repeat. The ratio must hit 1 at exactly k steps. This is an exact test; it establishes at most one completion, requiring at most two steps if 3 is not exceptional and at most its known exponent otherwise. It does not bound the unknown exceptional primes. The independent Python verifier tests seven planted cases including two lists of two exceptional blocks.

## Exactly one fourth power: the residue split and its exact control

For E=w⁴ and F=Φ₅(w)=1+w+w²+w³+w⁴, the 3-adic unit of A/h is F mod 3: all square-block sums have 3-adic unit 1, and m is an odd square. The negative unit is exactly w≡1 modulo 3. For the positive unit, w=3 or w≡2 modulo 3. In the latter case v_w(h)=4, since no square-block sum or Φ₅(w) supplies w. A valuation above two anywhere in h forces the sole fourth-power base, so in the positive branch there is at most one candidate. For example h=808125=3·5⁴·431 at D=91,p=17761,q=28704591719 forces w=5, but Φ₅(5)=781=11·71 cannot supply 431.

For the negative unit define M as the product of r^(v_r(A)+(v_r(h) mod 2)) over primes r≡2 modulo 3. These exact valuation conditions imply M|Φ₅(w), and reduction modulo 3 gives M≡−1. A prime factor r of M is either 5 appearing at most once, or r≡1 modulo 5. In the latter case the four roots modulo each required prime power are the four nonidentity fifth roots (simple modulo r and uniquely lifted). At 5 the root is 1 modulo 5 and its valuation is exactly one by the lifting-the-exponent identity. Intersect these classes with w≡1 modulo 3 and Φ₅(w)≤L before any reconstruction.

The strict crossing D=23,p=65609,q=99002865119 has A=1508983, h=754503, L=582398865626682409505580 and M=251501 prime. Its exact quartic-base cap is 873584. The roots modulo 3M are 112897, 338572, 641104 and 667933. Only 112897=17·29·229 and 667933=7·95419 are odd within the cap. Neither is prime. An independent literal Python enumeration and trial division verify the exclusion beyond p=65535. This is one excluded crossing for this profile, not an entire extended interval.

## Reproduced diagnostic counts

The attributed JavaScript census replay reproduces 19,558 strict crossings through p=65535. All 9,745 positive-unit crossings fail in this profile. On the negative side, 8,123 fail the elementary order test, another 142 are resolved by high denominator valuations and fixed-base reconstruction, and 355 of the remaining 1,548 fail the progression-prime test; 1,193 are not ruled out by that necessary test. The supplemental p=65537–68000 window yields 1,005 strict crossings, of which 64 have any possible quartic prime remaining on those tests. The literal Python controls independently check the stated examples, not the full aggregate. Neither the negative-unit search, arbitrary even profiles, nor Erdős 470(i) is closed by this return.
