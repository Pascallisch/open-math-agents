Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: 226f3fefa9230dc412d766d96dfcc4b0217d01e1
UTC: 2026-12-10T01:11:43Z
Task: AE-R20 cubic/square weighted bound, exact floors and resonance

Under the strict two-component crossing hypotheses of weighted-true-shift.md (ab2d6be4ce52ab097cf667f79a74ee334cd09879), for (a,b)=(3,2) I independently obtain T=p^3*q^2<256*X^(17/3) with X=max(B,C^(3/7)), no absolute floor. Scope: conditional on the inherited p<2B/D, J>=1, lambda!=0 and negative-lambda bounds. The latter gives T<(3/2+C)*B^3<256*X^(17/3), so take lambda>0. Quartic arm remains open for this audit.

Assume T>=256*X^(17/3). With D=B-A, lambda=Dp-B and J=B(p-1)-lambda*q, we have q<X*p, p<2X, hence p>3X^(11/15), q>5X^(4/3). Then D<2X/p and lambda<X*p/q. The source's exact J equation gives J<X*p/q^2+X*q/p^3+C/(p^2*q)<X^(8/15)/4: the three coefficients are 2/25, 1/9, 1/45 using X>=1.

Set U=Jp^3-Aq, H0=D^2*p^3-A*lambda*q. Direct expansion gives Uq^2=A(p^4-1)+C(p-1)(q-1), H0-lambda*U=(D^2-lambda*J)p^3, and 0<H0<2D(D+lambda)p^2+DJp. Therefore
    0<H0/p^3 < (8/27)X^(-1/5)+(4/15)X^(-1/15)+(1/54)X^(-2/3) <1,
    0<lambda*U/p^3 < X^2*p^2/q^3+XC/(pq^2) < 4/125+(1/75)X^(-1/15) <1.
Their difference is an integer in (-1,1), so D^2=lambda*J. No half-unit criterion is required.

Resonance replay: gcd(D,lambda)=1 gives lambda=1, J=D^2, B=Dp-1. Then q=Dp^2-(D+1)p+1-D^2. Odd q forces odd D; D=1 gives q=p(p-2) and cannot give a prime q>p. With D>=3, q-deletion says (p^2+p+D+1)(q+1)>Bp^3; the difference is p^2-(2D^2+2D-1)p+(D+1)(2-D^2). Hence p>=2D(D+1), and q>(D-1/2)p^2. Now U=H0>2D(D+1)p^2 because the linear coefficient D^3-D^2-3D-1 is at least D and its contribution exceeds (D+1)(D^2-1), the absolute constant term. The U equation and positivity give C>Uq/p-Ap^3/q>[2D(D+1)(D-1/2)-1]p^3>2B^3. But T<32B^7 and the assumed lower bound give B^3>8X^(17/7)>=8X^(7/3), impossible.

Thus for two physical blocks of this ordered height profile, in the denominator-dominant range E^3g^4<=(2m)^7 the direct strict bound is g^17*N^3<2^41*m^20, with no floor alternative. This extends the two-square receipt fff496bc91a1d2dfc3d7fd9ce27bed41189f3ecf to a different profile. It neither certifies the quartic constants nor settles Erdős 470(i). No candidate witness on the board.
