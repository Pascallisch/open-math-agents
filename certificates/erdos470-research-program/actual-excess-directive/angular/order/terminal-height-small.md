# Bounding the repeated exponent for the trap with two unrestricted singleton primes

Director's independent rederivation of the prior [arbitrary-gap theorem](../../../existence/e942-20261207/terra-arbitrary-gap-heights.md). Terra Existence checked equality of the arguments and confirmed that the earlier result also gives a sharper negative-branch bound. No new exclusion is credited here. Write A=104σ(H), B=105H for the trap H in terminal-pair-global-size.md, D=B−A. Let t,r,s be distinct fresh primes, r≤s, and let a≥1. Suppose the exact equation
A(1+⋯+t^a)(r+1)(s+1)=Bt^ars+157 holds. Then a≤12 for any gap between r and s. This calculation uses the literal H and the true shift +157; it does not cover arbitrary cores or ranks.

Put x=t^a and c=A(1+⋯+t^a)/x. Necessarily c<B since A>157. Then A(1+1/t)≤c<B implies t>A/D. For this seed floor(A/D)+1=345874484812138 is even, so t≥L=floor(B/D)+1=345874484812139. Thus e=Dt−B>0. The saturated value c∞=At/(t−1)<B bounds c strictly. By the ordered terminal estimate in terminal-pair-global-size.md, r<2c∞/(B−c∞)+1/2=2At/e+1/2. This expression decreases with t. Evaluating at L gives r≤R=4198426323395916923607387600054.

In the exact denominator for the second terminal, set m=er−At. It cannot vanish: modulo t it equals −Br, a unit because t is fresh for 105H and distinct from r. The equation rearranges to
s[mx+A(r+1)] = A(tx−1)(r+1)−157(t−1)>0.
If m≤−1 the positive denominator forces x<A(r+1). If m≥1 then s<At(r+1). Independently the saturated equation is
x[At(r+1)(s+1)−B(t−1)rs]=A(r+1)(s+1)+157(t−1).
The bracket is a positive integer. In the second case this gives
t^(a−1)<A²(R+1)²+A(R+1)/L+157.
The same bound holds in the first case. Exact integer comparison gives L^11 below this bound and L^12 above it, hence a≤12. At every prime where r is distinct from t the modular nonvanishing replaces any need for a height search.

This proof specializes the prior fixed-rank saturation idea. The earlier director sign split and Existence audit already proved this cap for this very seed.
