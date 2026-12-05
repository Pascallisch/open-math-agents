# A targeted rough precursor for W=33705

Take the certified alternate seed W=33705=9·3745, with D(W)=18 and σ(W)=2·9·3744. A unitary extension M=WU has the same deficiency exactly when

    3745U−3744σ(U)=1.                                      (1)

Consequently U≡1 mod3744 and σ(U)≡1 mod3745. In particular every partial prefix V of U must have gcd(σ(V),3745)=1: otherwise its output factor remains in σ(U). These are necessary conditions at arbitrary rank and exponents.

## Exact obstruction to a prescribed progression

If all fresh bases of U are 1 mod3745, (1) forces the product of their successor lengths ∏(aᵢ+1)≡1 mod3745. In particular an all-singleton or all-square family needs a multiple of 636 bases, since ord₃₇₄₅(2)=ord₃₇₄₅(3)=636. This is independent of the sizes of the bases and already rules out a 10-base construction in those uniform families.

The mixed singleton/square version is sharper. If r bases have exponent 1 and s exponent 2, then, using 3745=5·7·107, the condition 2^r3^s≡1 is equivalent to

    r+3s≡0 (mod 4),   2r+s≡0 (mod 6),   r+70s≡0 (mod 106).

The finite exact check in `rough_precursor_33705.py` shows no nonzero solution with r+s<60; (r,s)=(24,36) meets all three. Thus at least 60 blocks are necessary in this prescribed progression, but the congruences do not imply an exact precursor exists.

## A genuine near-deficient prefix

Choose the first nine primes above W satisfying gcd(p+1,3745)=1:

    33713,33721,33751,33757,33773,33791,33797,33827,33857.

Their product V is unitary to W and preserves the old gap because every base exceeds W. Put S=σ(V). The exact deficient numerator is

    δ=3745V−3744S
     =129220291078182113250052853139063431143 > 0.

Hence WV is genuinely deficient, with D(WV)=18δ, and gcd(S,3745)=1 passes the elementary output-coprimality filter. If a fresh terminal singleton p completed (1), it would have to be

    p=(3745V+1)/δ−1.

The exact gcd of 3745V+1 and δ is 1, so this quotient is not an integer. The floor of the formal p is 1658173; it is not a candidate. The script verifies all stated primes, values, congruences and the nonintegrality. This is one explicit near-deficient prefix, not a search over all prefixes or a witness.
