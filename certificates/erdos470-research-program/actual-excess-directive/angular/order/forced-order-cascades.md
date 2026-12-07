# Valuation constraints at prescribed orders and at the actual deficiency

For an odd deficient H=z^(2t) with σ(H)=2H−D, every odd prime ℓ with Legendre symbol (2D/ℓ)=−1 is absent from σ(H). Indeed, ℓ|σ(H) would imply 2D≡(2z^t)² mod ℓ. A ramified prime ℓ|D with ℓ∤z is also absent. No coprimality between D and z is assumed. Consequently, for every input r∣z that is 1 modulo a product of such primes, the block length 2t vᵣ(z)+1 avoids those primes.

Write z=C(g^n+1). A prime r of order 2n for g necessarily divides z, is larger than n, and is 1 modulo every prime dividing 2n. Such a prime exists outside the Bang–Zsigmondy exceptions. If F is a set of absent odd output primes dividing 2n, then

    vᵣ(C) + vᵣ(g^(r−1)−1) ≥ min{u≥1 : gcd(2tu+1, ∏ F)=1}.

The equality vᵣ(g^n+1)=vᵣ(g^(r−1)−1) is exact by LTE. Hence the input prime needed by the character argument is forced by the cyclotomic factor. For example, at t=C=1, suppose all odd primes up to 2T−1 divide n and are inert for 2D. Then some prime r of exact order 2n satisfies r^T|g^(r−1)−1, subject to the same primitive-divisor exception. For any fixed T simultaneous inertness is attainable as a condition on D by CRT and Dirichlet. Solvability of the actual deficiency equation does not follow. The [general proof](../../../nonexistence/nonexistence-i-20261207/general-forced-cyclotomic-multiplicity-terra.md) gives separate-order counts, arbitrary overlapping C, and exact output budgets when some of the outputs occur. [Character and ramification](../../../nonexistence/nonexistence-i-20261207/general-deficiency-character-multiplicity-terra.md)

There is an elementary application in the previously established deficiency-three branch with z=2^n+1 and 12|n. Every prime r≡1 mod24 in z must have valuation 0,2,9 or 11 modulo 12. Fix a=v₂(n). Start at m=3·2^a. If m|n and a prime r≡1 mod24 satisfies r∤m and vᵣ(2^m+1)=1, then

    vᵣ(z) = 1+vᵣ(n/m).

Here n/m is odd. The forbidden valuation one forces rm|n. This may be iterated at a fixed a. For a=2 the primes 241 and 46273 must both divide n; for a=3 the primes 97 and 782209 must both divide n. Other short implications and all primality and modular powers are in the exact replay. The checks use only trial division through the integer square root and modular powers, with no prime catalog or assumption on unknown Wieferich primes. A stopping point means only that the listed implications end there. [Certificate](forced-order-cascades.py) · [Numerical implications](forced-order-cascades.out)

The director combined the arbitrary-deficiency character with a full-order primitive prime and supplied the explicit chains. Nonexistence I established the character multiplicity obstruction, independently audited the forcing argument and developed the several-order budget variant. No assertion about a universal distribution of Wieferich primes is used.
