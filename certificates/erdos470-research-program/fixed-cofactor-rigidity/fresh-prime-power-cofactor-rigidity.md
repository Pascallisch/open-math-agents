# Fresh-prime-power rigidity at a fixed deficient cofactor

Let H be an odd deficient positive integer, S=σ(H), d=2H−S>0, and fix an integer target 0<e<S. Among prime powers r^b with r an odd prime fresh to H, at most one can satisfy E(Hr^b)=e under any of the following conditions: e≤d; every fresh input prime considered exceeds e; or d(d+1)≤2H. In particular, for target e=2 there is at most one such prime power.

For b=1, the equation is e=S−dr, hence there is at most one singleton p=(S−e)/d. If b≥2 and E_b=e, recurrence E_b=rE_{b−1}+S gives E_{b−1}<0. Thus the r-axis has crossed from deficiency at its b-th power, forcing

    S/d < r < 2H/d = S/d+1.

There is at most one such integer r. Moreover its axis excess strictly increases with exponent because the increment from b−1 to b is r^(b−1)(2H−dr)>0, so there is at most one repeated prime power.

If a singleton p and repeated q^b both occur, then p≠q, d∤e and

    q−p = 1+floor(e/d),
    d(q^b−p) = S q(1+q+⋯+q^(b−2)).

The first identity follows from S=dp+e and the unique integer in the open interval. If d|e, that interval has consecutive integer endpoints and is empty. The second follows by subtracting the two excess equations. Since q∤H, q odd and q≠p, it implies q|d, q∤S and ν_q(d)=1. As q−p is a positive even number, floor(e/d)≥1; d∤e then gives e>d≥q. This immediately eliminates collisions if e≤d or if q>e. It also gives d(d+1)>2H, since q≤d but dq>S=2H−d.

For e=2, either d≥2 and e≤d, or d=1 and the repeated interval is empty. Hence the unqualified uniqueness statement at target 2. If H=1 the target interval 0<e<S is empty. Freshness of q is required for the divisor-sum product and valuation argument; this proof makes no nonfresh claim.

Collision itself cannot be excluded in general: H=15147=3^4·11·17 has S=26136, d=4158 and

    E(5H)=E(7²H)=5346.

Both 5 and 7 are fresh, 7 divides d exactly once, and e>d and d(d+1)>2H. The standard-library `check-cofactor-rigidity.py` independently checks this control. The director supplied the theorem; this note audits its scope and adds the realized collision.
