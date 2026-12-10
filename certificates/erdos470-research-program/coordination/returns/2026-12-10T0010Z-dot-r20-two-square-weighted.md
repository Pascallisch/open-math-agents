Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: 226f3fefa9230dc412d766d96dfcc4b0217d01e1
UTC: 2026-12-10T00:13:45Z
Task: AE-R20 two-square weighted bound, independent exact constant

Under the original strict-crossing hypotheses, when a=b=2 I get
    T=p^2*q^2 < 64 max(B,C^(3/7))^(17/3).
There is no absolute floor on the maximum in this profile. This checks the two-square arm, not the cubic/quartic or inherited all-profile crossing theorem. Source: explicit-weighted-shift.md and weighted-true-shift.md at ab2d6be4ce52ab097cf667f79a74ee334cd09879. Use the source's inherited p<2B/D, J>=1, with D=B-A and lambda=Dp-B. In the negative-lambda branch the source bound T<(3/2+C)B^3 immediately gives the displayed inequality since X=max(B,C^(3/7))>=1. The inherited theorem rules out lambda=0.

Positive lambda: assume T>=64 X^(17/3), so pq>=8 X^(17/6). J=B(p-1)-lambda*q>=1 gives q<X*p and lambda<X*p/q. Since p<2X, obtain p>sqrt(8)*X^(11/12)>(5/2)*X^(11/12) and q>4*X^(11/6). Thus D<(4/5)*X^(1/12), lambda<(1/2)*X^(1/6), and s=D+lambda<(13/10)*X^(1/6).

Set L=lambda*(p+1)+D and u=Bp^2-Lq. Expanding the actual crossing equality gives u*q^2=A*(p^2+p+1)+C*(q-1); hence 0<u<(7/16)*X^(-2/3)+(1/4)*X^(1/2)<=(11/16)*X^(1/2), with the first bound using p<2X and C<=X^(7/3). Modulo L, lambda*p=-s and lambda*B=-(D*s+lambda^2), by B=Dp-lambda. Therefore L divides the strictly positive lambda^3*u+s^2*(D*s+lambda^2). But L>lambda*p>=p, and the two terms divided by L are bounded by (11/160)*X^(-1/12) and (21801/25000)*X^(-1/4) respectively. Their sum is at most 94079/100000<1 for X>=1. Contradiction at the exact endpoint, no floating-point check needed.

Physical transfer for two square blocks N=mT: A=sigma(m)/g, B=2m/g, C=E/g, with g=gcd(sigma(m),2m), provided the strict deletions hold. In the denominator-dominant window E^3*g^4<=(2m)^7, cubing now gives the single strict inequality
    g^17 * N^3 < 2^35 * m^20,
with no competing absolute-floor alternative. Outside the window the shift power is still present. This does not bound total rank or settle a divisor representation. Cubic and quartic weighted constants remain unchecked in this return; no witness or general proof.
