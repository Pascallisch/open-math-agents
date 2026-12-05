# A full-prime-block bound for odd deficient-perfect integers

Let y be odd, g=2y−σ(y)>0 and g|y. For every full prime block q^b∥y,

  2y ≥ (3q+1)q^b.

This confirms the proposed 3q^{b+1}≤2y and improves it by q^b. Equality in the original bound is impossible because q and y/q^b are odd. More precisely, writing A=y/q^b, A is an odd square coprime to q, and must be at least the least odd square greater than 3q/2 that is coprime to q. No density or rank hypothesis is used. The large-prime direction was motivated by Duet's C2-B return; the proof here is an independent exact argument.

## Proof

Since y and g are odd, σ(y)=2y−g is odd. An odd integer has odd divisor sum exactly when it is a square, so y is square. Put A=y/q^b and C=σ(A). Then b is positive even, A is an odd square, q∤A, C is odd, and C<2A because the divisor-sum index cannot decrease under divisibility and y is deficient.

Suppose toward a contradiction that A<3q/2.

First consider q|C. As C is odd and 0<C<2A<3q, necessarily C=q. In

  g=2Aq^b−C(1+q+⋯+q^b),

this gives ν_q(g)=1. Write g=qt. Since g|q^b A and q∤A, t|A. Dividing the displayed equation by q shows t≡−1 mod q. But t is odd and 0<t≤A<3q/2: the first positive representative q−1 is even, while the next, 2q−1, exceeds 3q/2. Contradiction.

Hence q∤C. The same equation modulo q gives q∤g, so g|A. Define the odd nonzero integer

  K=(2A−C)(q−1)−C.

Multiplying the divisor-sum equation by q−1 gives

  Kq^b=(q−1)g−C.                                    (1)

If g<A, then g is a proper odd divisor of A and g≤A/3. Both (q−1)g and C are nonnegative and strictly less than q²: the first because A<3q/2, the second because C<3q≤q². Their difference therefore has absolute value <q², contradicting (1) and b≥2. Thus g=A.

For q≥5 the right side of (1) is positive, because C<2A and q−1≥4. It is also strictly below (q−2)A<(3/2)q². Since K is a positive integer and b≥2 is even, (1) forces K=1 and b=2. Therefore

  C=(q−1)A−q².

Using A≤C<2A gives

  q+4≤A<q²/(q−3),

where the lower bound also uses A odd. For q≥13 the upper bound is less than q+4. For q=5 or 7 the lower bound contradicts A<3q/2. At q=11 the only remaining odd integer is A=15, which is not a square.

For q=3, A<9/2 and A is an odd square, so A=1. Then y=3^b and g=(3^b+1)/2>1 is coprime to 3, so g cannot divide y. This completes the contradiction. Finally, 2A and 3q have opposite parity, so 2A≥3q+1.

`deficient_perfect_block_control.py` checks the finite q=5,7,11 comparisons and verifies the actual nontrivial seed y=3003² with g=819 against all four block bounds. Its q=3 numeric checks are merely controls; the displayed coprimality argument handles all positive even b. The theorem does not assert an odd weird number or classify deficient-perfect integers.
