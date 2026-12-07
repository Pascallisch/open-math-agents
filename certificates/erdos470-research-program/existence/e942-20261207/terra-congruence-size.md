# Congruence and size exclusions for the norm prefix

Internal calculation, 7 December 2026. The director discovered the two-singleton congruence and size obstruction; the Terra existence lead independently reconstructed it from the original prefix and extended the method to the two-square case. Independent review and Dot approval of the extension remain outstanding. Neither exclusion covers other prefixes or additional new bases.

Let G be the norm prefix, B=104 sigma(G), A=105G-B, and R the least nonnegative residue of 157 B^(-1) mod A. The replay reconstructs G and checks A>0, B>157 and gcd(A,B)=1. The exact numerical bounds below are integer divisions, with no floating point.

## Director's two-singleton argument

For distinct new singleton primes s<=t, exact equality is A st=B(s+t+1)-157. Thus s+t is congruent to R-1 mod A. Positivity implies s>B/A and the smaller-prime argument gives s<=260222227300. Write s0=floor(B/A)+1=130111113650. The function

    t(s)=(B s+B-157)/(A s-B)

strictly decreases for s>B/A, so t<=floor(t(s0))=54854150808665764997982. The least residue (R-1) mod A has 658 digits and exceeds the upper bound smax+tmax. No such s,t exist, even as integers satisfying the stated lower support bound and coprimality assumptions used for the divisor-sum formula.

## Two-square extension

For distinct new square primes p<=q, exact equality modulo A gives

    L=p²q+pq²+p²+q²+pq+p+q+1 = R mod A.

Put H(x)=B(x²+x+1), K(x)=A x²-B(x+1). Exact equality also gives K(p)q²=H(p)(q+1)-157. Thus K(p)>0 and p>B/A. Directly K(130111113650)<=0 and K(130111113651)>0, with K increasing on the relevant range; p>=130111113651. Comparing both factors to the p factor gives p<=260222227303 as derived in `terra-two-square-bound.md`.

H(x)/K(x) decreases for K(x)>0, because H(x)/x²=B(1+1/x+1/x²) decreases. The quadratic gives q<H(p)/K(p)+1. Therefore

    q <= floor(H(130111113651)/K(130111113651))+1
      = 54854150807299686014330.

Substituting these p,q bounds in the positive polynomial L gives a 57-digit upper bound. R has 658 digits, and the replay checks Lmax<R directly. Since L>0 and R is the least nonnegative residue, the required congruence is impossible. This does not use primality beyond distinct, coprime prime bases being required for the stated divisor-sum formula.

## Reusable moving-prefix criterion

For any deficient prefix with A=105G-B>0, B=104 sigma(G)>157 and gcd(A,B)=1, define R as above. For the two-square model, set p0 to the least integer at least 943 with K(p0)>0, P=floor(2B/A+4), Q=floor(H(p0)/K(p0))+1. If p0>P the model is impossible; otherwise form the displayed polynomial L(P,Q). The exact inequality L(P,Q)<R certifies impossibility for two distinct new square primes >942. This criterion depends on the new prefix's own B,A,R; it gives no automatic assertion for other prefixes. An analogous singleton criterion compares (R-1) mod A to the sum of that prefix's corresponding upper bounds.
