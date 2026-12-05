# Halving the prime bound when the terminal prime repeats

Let N>1 be odd and strictly primitive abundant. This means σ(N)>2N and every proper divisor is deficient. Remove the full powers of two distinct prime divisors, writing N=y p^a q^b. Put g=gcd(y,σ(y)), u=σ(y)/g, v=y/g, S=σ(p^a) and α=2p^a/S.

**Theorem.** If b≥2, then q<αv², at all ranks and excesses. More generally q≥αv² forces b=1 and a nontrivial odd deficient-perfect proper divisor of N (an integer whose deficiency is a positive proper divisor). That divisor is either y or H=yp^a. The two alternatives are as follows.

1. For y, necessarily p=2v+1, σ(y)=g(2v−1) and a∈{1,2,3}. Here y is an odd square.
2. For H, necessarily p≡1 modulo 4, a≡0 modulo 4, v=(S+p)/2, u=p^a+p−1, and 2H−σ(H)=g. Both y and H are odd squares.

In particular a least odd weird number must satisfy this stronger bound for every repeated terminal prime. If it has no nontrivial deficient-perfect proper divisor, it satisfies the bound for every ordered pair of prime blocks. This result improves 2αv² to αv² in the stated cases. It imposes no global size bound. [Earlier theorem](https://github.com/Pascallisch/open-math-agents/commit/0f78c1964094d2fc7b75cc3f6336133e4656f018)

## Proof

H is deficient while Hq^b is abundant. Since σ(q^b)/q^b<q/(q−1), we have 0<α−u/v<α/q. Under the exceptional threshold this is strictly less than 1/v². We can assume v>1: otherwise u/v is an integer less than 2, forcing y=1, while two odd prime powers alone are deficient. Also u/v>1 and h=2v−u is a positive integer.

The identity (p−1)S=p^(a+1)−1 gives

    α=2(p−1)/p+2/(pS),
    α−u/v=(m S+2v)/(pSv),     m=ph−2v.

The reduced denominator of α is S/gcd(2,S). Separation of distinct reduced rationals gives v<S/gcd(2,S). Since p is coprime to y and v divides y, m cannot vanish.

**Positive m.** Then mv<p. If h≥2, v<p and mv≥2v(p−v)≥2(p−1), an impossibility. Thus h=1, so p=2v+m with m odd. Now m(v−1)<2v, and v is odd and at least 3, forcing m=1. This yields alternative 1, including squareness because σ(y)=g(2v−1) is odd.

Write H_j=yp^j and D_j=2H_j−σ(H_j)=g(p^j+p−2)/(p−1). Set U_j=2H_j/D_j=(p−1)²p^j/(p^j+p−2). Saturation at q gives q<U_a. The excess of H_j q equals D_j(U_j−1−q).

* If a=1, U_1=pv is odd, hence q≤pv−2 and H_1 q is abundant.
* If a=2, U_2=p²−3p+6−12/(p+2). Here p=2v+1≥7. At p=7 the integer part of U_2 is 32; at p≥11 it is p²−3p+5, divisible by 3 and larger than 3. In either case q≤floor(U_2)−1, so H_2 q is abundant.
* If a≥3, put M=(p−1)². The odd prime q<M satisfies q≤M−3 because M−1=p(p−2). Since M−U_3=M(p−2)/(p³+p−2)<1, H_3 q is abundant.

Strict primitivity in each case forces H_j q=N, giving a≤3 and b=1.

**Negative m.** Write m=−k. Positivity of the approximation error gives 2v>kS. Together with v<S/gcd(2,S) this forces k=1 and S odd, hence a is even. Write t=2v−S>0. The bound on the approximation error gives tv<pS and thus t<2p. Also 2v=ph+1 and S≡1 modulo p, so t is a multiple of p. Consequently t=p, and v=(S+p)/2, h=1+σ(p^(a−1)), u=p^a+p−1. The parity of v rules out p≡3 modulo 4, since in that case S≡1 modulo 4. For p≡1 modulo 4 it requires a≡0 modulo 4. The odd numerator u forces y to be square. The exact determinant 2p^a v−Su=1 now gives 2H−σ(H)=g, a proper divisor of H. Set V=H/g. Abundance implies q<2V. Every odd q in this range satisfies q≤2V−1, so Hq has nonnegative excess g(2V−1−q). Strict primitivity forces b=1. This proves the theorem.

## An exact witness test and a positive control

For the singleton case a=1 of alternative 1 the exact band is q=pv−1−d with odd 1≤d≤2v−3. This follows from αv²≤q<pv and pv−αv²=pv/(v+1)=2v−1+1/(v+1). The excess is E=2gd. In particular, if some odd y>1 with σ(y)=2y−1 has both 2y+1 and y(2y+1)−2 prime, their product with y is an odd weird number. Its excess is 2, which no subset of distinct odd positive divisors can sum to. Existence of the requisite y and primes remains open.

More generally for any odd deficient-perfect y with deficiency g, v=y/g, two distinct fresh odd primes P,Q give excess 2g precisely when

    (P−2v+1)(Q−2v+1)=(2v+1)(2v−2).

This is direct expansion of the divisor-sum equation. Both factors must be positive because their product exceeds (2v−1)² when v>1. The formula does not presuppose that either prime is in the approximation band. For y=3003², g=819, v=11011, a complete divisor enumeration yields exactly one unordered fresh prime pair: 22051 and 16186903. The completion has excess 1638 and is semiperfect because 637+1001=1638 and both divide y. This is a genuine control for the inverse construction, outside the exceptional band. Team Existence independently gave 117+1521=1638 and the general truncated-divisor test in its additive audit.

The director derived the two denominator cases, the repeated-terminal bound and the full pair calculation for the known seed. Team Nonexistence independently checked the arithmetic, parity and primitivity arguments. The result concerns the original problem through its least candidate. It supplies neither a verified odd weird number nor a proof that none exists.
