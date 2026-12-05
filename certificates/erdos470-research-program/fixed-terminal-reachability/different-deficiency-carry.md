# Different-deficiency carries and exact controls

Suppose W is an odd prefix with deficiency D(W)=210, 105|W, and proper-divisor sums covering [92,W−302]. Let M=WU be a unitary extension with deficiency D(M)=210h, where h|105, U>h, and W is sufficiently large (the late-shell bound W≥140289176831443395 is more than enough). Let P be a fresh prime, N=MP^a abundant, and suppose the special actual-excess digit

    T=2M−210hP=W−105.

Then N is semiperfect even when h≠1. Indeed

    E=T(1+P+...+P^{a−1})−210h,
    105P=M/h−T/(2h).

The second equality is integral: h|105|W|M and 2h|T since W/105 is odd. The uncorrected row coefficients are T−210h at row zero and T in the other rows j<a. In each adjacent pair (d,T), replace the coefficients by

    (d+105P,T−105)
      =(M/h+d−T/(2h), W−210),   d∈{T,T−210h}.

This preserves the weighted sum. M/h is a divisor of M strictly larger than W, because U>h; it is disjoint from the proper-W divisors. Both d−T/(2h) remainders lie in [92,W−302] for the stated W bound. The other coefficient W−210 is the sum of all proper divisors of W. Pair from row zero if a is even; if a is odd, leave T−210h unpaired in the old center. Every digit lies in a distinct row j<a, where all divisors of M are proper divisors of N. Complementing the represented excess gives a semiperfect representation of N. The result covers h∈{1,3,5,7,15,21,35,105}; it does not claim such a prime P or prefix exists, and it says nothing about other T values or h.

For the rank-106 seed shell, the previously verified k=1 congruence gives W/105≡1 mod3. From D(M)/(210)=h and U coprime to 3,

    (W/105)U−(W/105−1)σ(U)=h

shows 3∤h. Thus h=3,15,21,105 are already impossible in that specific shell; h=1,5,7,35 remain covered by the formal carry.

There is also an elementary all-height obstruction for h=3 when M=Wp is a single new prime block. Writing W=105K, D(M)=630 forces p=K+2. At T=W−105 the prescribed P is (2K+1)(K+1)/6. For odd K≥11, it is either nonintegral (3|K) or composite: if K≡1 mod3 use ((2K+1)/3)((K+1)/2), while if K≡2 mod3 use (2K+1)((K+1)/6).

## Actual abundant controls

`different_deficiency_controls.py` verifies W=43785 has D(W)=210 and exhibits two distinct strictly primitive abundant semiperfect numbers:

* p=419,q=58237: D(Wp)=630 and E(Wpq)=1890, represented by 973+417+315+63+45+35+21+9+7+5.
* p=421,q=35107: D(Wp)=1050 and E(Wpq)=3570, represented by 1251+973+695+315+139+63+45+35+21+15+9+5+3+1.

Both use a different seed and lie outside the recovered C-based low-fringe hypotheses. They are genuine abundant controls, not weird numbers, and do not satisfy the special T=W−105 condition. The same script verifies a formal h=5 digit identity and disjoint divisor rows using W=483945, but its chosen M is actually abundant, so that formal arithmetic check is not an example satisfying the theorem's deficiency hypothesis.
