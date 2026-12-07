# Local tests and two-singleton construction for the norm prefix

Internal existence-lead work, 7 December 2026. The director has independently confirmed the previous mod-17 exclusion of a single new square. The results below have not received independent review or Dot approval. G is exactly the norm prefix in `HANDOFF-MAX-TO-TERRA-HIGH.md`; B=104 sigma(G), C=105G, and A=C-B>0.

## Two new squares

For Q=G p² q², with new distinct prime bases, exact equality is

    F(p,q)=B(p²+p+1)(q²+q+1)-C p²q²-157=0.

For each odd prime ℓ<200 the local replay finds p,q nonzero mod ℓ and a nonzero partial derivative of F. Multivariate Hensel lifting therefore yields unit solutions mod every power of each such ℓ. At 2, F(1,1) is divisible by 8 and its q-derivative has 2-adic valuation one; generalized Hensel lifting gives odd solutions to all powers. The program explicitly lifts through 2^1000. CRT combines any prescribed powers from this finite set into independent unit residue classes for p and q, and Dirichlet supplies arbitrarily large distinct primes in each class. This is a statement about local tests, not a global exact solution or all primes ℓ.

Set H=B(x²+x+1), K=C x²-H. A two-square solution supplies y=2Kq-H on the quartic curve

    y²=H²+4K(H-157).

Its coefficients modulo 5 from x⁴ to constant are [2,4,3,1,4], and its discriminant is 4 mod 5. The quartic is therefore squarefree over Q, and the smooth projective curve has genus one. An integral point must still satisfy the root-divisibility condition, prime and support conditions, and all actual-excess requirements. No rational point or elliptic model is claimed.

## Odd singleton obstruction

Here B=157=1 mod 3 and C=0 mod 3. Every new prime base exceeds 942. For a singleton, sigma(p)=p+1 is 0 or 2 mod 3; for a square, sigma(p²) is 0 or 1. Thus any exact solution obtained from G by adding only singletons and squares requires every new singleton base to be 1 mod 3, every new square base to be 2 mod 3, and an even number of singletons. This eliminates a new singleton plus a new square, and more generally any odd number of singleton bases with any number of squares, for this prefix only.

An additional single fourth power cannot pass even the fixed prefix-output divisibility: C=9 mod 13, so the needed fourth power is -157/C=10 mod 13, whereas unit fourth powers are 1, 3, 9.

## Two singleton construction

Let Q=G s t, with distinct new prime bases. The exact equation is

    A s t-B(s+t)-(B-157)=0,
    (A s-B)(A t-B)=T,    T=B²+A(B-157).

Both factors are positive: their product is positive and neither can be nonpositive in the original equation. The independent replay verifies gcd(A,B)=1, hence T=B² mod A. Conversely, select a positive divisor d of T with d=-B mod A. Then T/d=-B mod A automatically, since d is a unit mod A; define

    s=(d+B)/A,   t=(T/d+B)/A.

If these are distinct primes greater than 942 and coprime to G, the exact equation follows, and the actual excess of N=315Q is exactly 942. A genuine weird-number claim still requires actual nonrepresentation of that same excess, plus independent primality and arithmetic review. Necessary restrictions are s=t=1 mod 3 and s+t=569 mod 599. If s<t, then 130111113650<=s<=260222227300. The lower bound follows from A s-B>0. The upper follows from A s²<B(2s+1) and s>B/A.

T has 1,340 digits and no prime divisor below 1,000. The replay does not factor T or claim a candidate. This divisor construction is exact but its practical cost is unassessed; no large search has been initiated.
