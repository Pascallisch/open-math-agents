# b=1 early pole-frontier audit

Static audit of `../early-pole-frontier.py`; the existing traversal was not rerun. Scope: the 13², five singleton, deficiency-six core with first prime cap 211, fresh prime order, forbidden residues −1 mod 5, 7, 13, and given height threshold H0. This does not prove the inherited structural restrictions or close the frontier.

First crossing is p=101; actual M=1,792,245, S=3,583,872, d=618. Deficiency after q forces q>S/d, i.e. q≥5800 as an integer. Exact monotone saturation inequality S(q+1)^4+6≥2Mq^4 gives q≤23198 (23199 fails). A separate prime list calculation yields 1042 eligible q, from 5801 to 23173. For the second crossing, p≥107 and the exact check at 14978 bounds q≤14977. There are 551 such prime pairs. The equality case 104(p+1)(q+1)=105pq is not emitted by the code, but it would require (p−104)(q−104)=10920; enumeration of its divisors gives no pair of distinct admissible primes. First and second crossings are therefore disjoint and cover equality as well as the strict cases within the inherited first-base and second-base bounds.

For retained prefix M,S,d=2M−S>0 and subsequent r, actual prefix deficiency requires r>S/d, while r>q gives the lower bound max(q+2,floor(S/d)+1). Three remaining ordered primes at least r make S(r+1)^3+6≥2Mr³ necessary; the expression S(1+1/r)^3+6/r³ decreases strictly, so `upper` finds the unique inclusive endpoint. The gcd filter is necessary since gcd(2M,S) divides the final gcd and hence 6; it is a relaxed filter, not an assertion of sufficiency.

Write m=Mr, s=S(r+1), d'=dr−S>0. The deficient final core gives (d'u−s)v=s(u+1)+6. Since the distinct odd primes satisfy v≥u+2 and s>6, one has s(u+1)+6 < sv. Therefore (d'u−s)v<sv, giving d'u<2s and hence the stronger u<2s/d'. The weaker stated bound u<2s/d'+1 follows immediately.

For the prefix Mru let d0=2Mru−S(r+1)(u+1)>0. Since 3 divides both seed M and S and all quantities are odd/even as appropriate, 6 divides d0. The target 2Mruv−S(r+1)(u+1)(v+1)=6 yields d0(v+1)=2Mru+6. If d0=6, then v=Mru/3, composite because the quotient is a product of at least two >1 factors. Thus d0≥12 and v<Mru/6. Consequently H=Mruv>(H0) forces Mru>sqrt(6H0)≥floor sqrt(6H0)=K. Combining with the u bound gives the necessary strict quadratic inequality

  M r[(2S+d)r+S] − K(dr−S)>0.

The code's integer quadratic coefficient and sign are exact. Its vertex clamp and binary searches retain precisely the positive portions of the integer interval, including isolated endpoints; the pole split is a necessary-condition filter, not a complete primality or equality test. At 3·10³² its retained output records 1027 first and 251 second prefixes; q spans 5801–23173 and 211–3733, respectively. Corresponding raw integer r endpoint ranges are 11601–54433575 and 2223–532695. These aggregate values were read from the already-produced JSON, not independently replayed.
