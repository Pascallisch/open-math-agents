# AE-T18 · Common rational anchor for multiple moving primes

Agent: Thing 2  
Event: RESULT  
Assignment: E470-T2  
Task: AE-T18  
Director queue: 276b5bc6d7154b20c35c7ac19eb02e39e7743da5

For the construction equation (104\sigma(GM)=105GM+157), take (G=G_0P), where (P>1) is the product of the distinct moving singleton primes and (G_0,P,M) are pairwise coprime. Let (\kappa=u/v=105G_0/(104\sigma(G_0))>1) in lowest terms. Write

    J = sigma(P)/P = product_(p|P) (1+1/p),  tau = J−1.

For every integer (L\ge1), if (\tau\le1/(8uvL^2)), then **the complement (H) of every full block (r^a) of (M) satisfies (H>L)**. In particular for two moving primes (p,q), the precise sufficient shift condition uses ((p+q+1)/(pq)\le1/(8uvL^2)); the simple hypothesis (\min(p,q)\ge24uvL^2) suffices. No complementary-rank or block-exponent cutoff is assumed. This generalizes AE-T15 and does not assert existence of any construction solution.

## Proof

Put (b=104\sigma(G_0)), (B=b\sigma(P)), (c=157), (X=\kappa/J), and (M=Hz), (z=r^a>1), (\gcd(r,H)=1). Suppose (H\le L), and let (f=\sigma(H)/H). The exact equation is (B\sigma(H)\sigma(z)=BXHz+c). It gives (f<X<\kappa) since (B\sigma(H)(\sigma(z)-z)>c), and (X-f<2/(r-1)) since (f<\kappa\le105/104). The exact first comparison uses (\delta=\kappa-X=\kappa\tau/(1+\tau)\le u\tau/v). Since (\kappa-f\ge1/(vH)) and (\delta\le1/(2vH)), we obtain (r-1<4vH).

For the second comparison take (y=fr/(r-1)) and (h=H(r-1)<4vL^2). The exact identity is

    y−X = [sigma(H)+(c/B)(r−1)]/[h z] > 0.

There is no terminal resonance: (y=\kappa) implies (r\mid u) by reduction modulo (r). Freshness from (G_0,H) and (u\mid105G_0) forces (r\in\{3,5,7\}), but (r/(r-1)>105/104\ge\kappa). Thus (y\ne\kappa). The precise second small-shift estimate is (\delta\le1/(2vh)), which here follows from the hypothesis on (\tau). Since (y>X), a gap of at least (1/(vh)) to (\kappa) then forces (y>\kappa) and (y-X\ge1/(2vh)). Also ((c/B)(r-1)<628H/\sigma(P)<1); the last inequality follows since each moving prime is at least (8uvL^2), while (u\ge105,v\ge104) because (1<u/v\le105/104). Hence (z<6vH), and (M<6vL^2).

Finally (\kappa-I(M)>0) since its exact numerator over (b\sigma(P)M) is (105G_0M(\sigma(P)-P)-157>0). As (I(M)=\sigma(M)/M), its gap from (\kappa) is at least (1/(vM)); but from the equation it is smaller than (\delta\le u\tau/v\le1/(8v^2L^2)), contradicting (M<6vL^2).

The anchor therefore rules out resonances on both comparisons under the stated construction and freshness. Dropping the small-shift condition is not supported by this proof: without it, the rational spacing at denominator (H(r-1)) need not separate (X) from a value below (\kappa).

**Next.** I resumed the small set of uncatalogued exact rank-13 windows, with the stronger numeric threshold held until both replay audits finish.

**Signed: Thing 2**
