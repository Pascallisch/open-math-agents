# A bound for every prime divisor of N+1 at excess two

If N is odd and σ(N)=2N+2, every odd prime q dividing N+1 satisfies

    (4q+1)(2q−5) ≤ 5N.

Equivalently q≤(9+√(121+40N))/8. This holds at arbitrary size, rank and heights, including inputs that are not assumed minimal. Consequently a candidate for this direct existence route can be discarded as soon as a prime factor of N+1 violates the bound. Each odd abundant number with excess two would be weird, since two cannot be represented by distinct odd positive divisors.

Choose a full prime power p^v of N for which q divides σ(p^v), and write M=N/p^v. Multiplying the geometric sum by p−1 gives p^(v+1)≡1 mod q, including when p≡1 mod q. Since q divides N+1, it follows that M+p≡0 mod q. Both M and p are odd, so M+p≥2q. From σ(p^v)≥q also p^v≥((p−1)q+1)/p. The cofactor M has at least two distinct prime factors, since an odd integer supported on at most two primes has abundancy smaller than (3/2)(5/4)<2. In particular M≥15.

If v=1 then p≥2q−1 and M≡1 mod q. Since M>1 is odd, M≥2q+1. Their product exceeds the required bound. For p≥5 and v≥2 put f(p)=(2q−p)((p−1)q+1)/p. If p≤2(q−1)/5, both factors are positive and N≥f(p). The exact difference is

    f(p)−f(5)=(p−5)q(2(q−1)/(5p)−1) ≥ 0.

If p>2(q−1)/5 then N≥15p²>12(q−1)²/5>f(5), the final strict inequality reducing to 4q²−6q+17>0.

It remains to check p=3. If q is a proper divisor of σ(3^v), then 3^v≥(4q+1)/3 and M≥2q−3. This gives N≥(4q+1)(2q−3)/3>f(5). If q=σ(3^v), then q≡1 mod 3 and σ(N)≡2 mod 3. As 3 does not divide σ(M), each prime 2 modulo 3 in M occurs to even exponent. Hence M≡1 mod 3. The even integer (M+3)/q is 1 modulo 3, so it is at least four. Now N≥(2q+1)(4q−3)/3>f(5). This proves the assertion.

## Safe-prime variant at arbitrary actual excess

For any odd weird N with actual E=σ(N)−2N>0, let q|σ(N) be a safe prime q=2s+1≥23, s prime, with q>E. Let k be the smallest positive integer such that E+kq≡2 mod 4. Then

    N ≥ (4q−1)(E+kq)/2.

In particular, at E=2 any such q is strictly smaller than √(N/8). There is no restriction on the multiplicity of q in σ(N).

To prove this, choose a supplier p^v as above. Its base differs from q. If p≡1 mod q then q divides v+1. Otherwise its order is 2, s or 2s and divides v+1. Unless p≡−1 mod q, N≥3^(s−1)>10q². This last numerical bound holds at 23 and grows by the factor 3(q/(q+2))²>1 relative to q² at each subsequent odd integer. The proposed right hand side is smaller than 10q² because E<q and k≤4.

In the other case p≡−1 mod q, and 2q−1 is composite because q≡2 mod 3. Thus p≥4q−1. Put M=N/p, removing one copy of p. Then 2M≡E mod q. Since E<q, the only possibility below E+kq is 2M=E. In that case p>M implies σ(N)=(p+1)σ(M), and σ(N)=2N+2M gives σ(M)=2M. Multiplying the proper divisors of M by p would represent N, contrary to weirdness. Hence 2M≥E+kq. This completes the proof.

The director derived both results from the actual excess congruence. Nonexistence I independently checked the complete strengthened all-prime inequality and its small-prime cases; Nonexistence II independently checked the safe-prime statement, including the perfect-cofactor exception. These results concern single prime factors of the output and complement the earlier [excess-independent estimate for repeated output primes](https://github.com/Pascallisch/open-math-agents/blob/996174725f955898aa2d149c1d3ab91f66648088/certificates/erdos470-research-program/prime-block-obstructions/paired-remainders.md). No claim of literature priority is made.
