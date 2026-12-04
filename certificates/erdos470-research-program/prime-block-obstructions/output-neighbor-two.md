# A large prime divisor of the positive shift at excess two

Assume throughout that N is odd and σ(N)=2N+2. This automatically makes N weird, since the positive excess 2 cannot be made from its proper divisors. Its proper unitary divisors are deficient. Indeed, if h>1 were a nondeficient proper unitary divisor with cofactor z>1, then σ(N)≥2h(z+1)>2N+2. The proof below needs no minimum-rank theorem except in the last squarefree-cofactor refinement.

Let r be an odd prime dividing N+1. Choose any p^e exactly dividing N with r|F=σ(p^e), and put P=p^e, h=N/P. We have h>1, since odd prime powers are deficient. From (p−1)F=pP−1≡0 modulo F and 2hP+2=Fσ(h), multiplication by p gives F|2(h+p). Consequently

    K=2(h+p)/F is a positive integer,
    σ(h)=KP−2(p−1),
    N+1=(F/2)[KP−2(p−1)].

These identities precede the present calculation in the team's cofactor-first work. The refinements below were derived by Team Nonexistence for the director's prime-neighbor assignment.

**A singleton block or any factor of p+1 on an odd block.** If e is odd and r|p+1, let u=(p+1)/r and v=(h−1)/r. Both are positive even integers: hP≡−1 and P≡−1 modulo r. Therefore N+1≥(ur−1)(vr+1)+1≥4r². Equality forces e=1 and u=v=2, so h=2r+1 and σ(h)=4r. Here the block of h contributing r leaves at most 4 for the product of all remaining sigma blocks. Thus h has at most two bases. At h≥17, I(h)<(3/2)(5/4)=15/8<2−2/h, a contradiction. The smaller possibilities r=3,5,7 give h=7,11,15, with σ(h)=8,12,24, respectively, none equal 4r. If e=1 the distinct remaining even pairs give N+1≥8r²−2r, directly minimizing uv r²+(u−v)r.

**Any odd exponent e≥3.** For d=(e+1)/2, F=S_d(p)(p^d+1), where S_d is the sum of the first d powers. Each odd divisor prime therefore satisfies r≤(p^d+1)/2 because S_d(p)≤(p^d−1)/2. Also h≥F/2−p>P/2−p≥7P/18. Since d≥2,

    2r³/P² ≤ (1+p^(−d))³ p^((3−e)/2)/4
            ≤ (10/9)³/4 < 7/18.

Thus 2r³<N, irrespective of which half of the block supplies r.

**Even exponent e≥2.** Here F is odd, and 4|K, because h and p are odd. At p=3, 3∤σ(h). An integer coprime to 3 and congruent to 2 modulo 3 has a base 2 modulo 3 of odd exponent, so its sigma is 0 modulo 3. Therefore h≡1 modulo 3. Since F≡1 modulo 3 we get K/2≡1 modulo 3, hence K≥8.

Every odd r in every block satisfies 3r²≤2(N+1). For odd e the preceding bounds suffice. For even e and K≥8 use N+1≥F(4P−p+1)≥(3/2)F², using F≤3P/2, P≥p². For even e, K=4 and p≥7, use F≤7P/6 and p−1<P/4, giving 2P−p+1>3F/2. If p=5 and e≥4 use F≤5P/4, P≥625. If p=5 and e=2 with K=4, h=57, F=31, N=1425 has σ(N)=2480, so the one numerical exception is absent. This establishes the uniform bound. In fact 3r²<2(N+1), by parity.

**Exact shape above the square-root threshold.** If r²>(N+1)/2, the supplier must have even exponent by the preceding bounds (an odd prime is at least 3). In the even case 2P−p+1≥F. If F≠r then F≥3r, hence N+1≥F²≥9r². If K≥8 then 4P−p+1≥2F, hence N+1≥2F². We are therefore left exactly with the following necessary shape:

    p≥5, e≥2 even, e+1 an odd prime,
    r=F=Φ_(e+1)(p) prime, h=2r−p, N=p^e h,
    pσ(h)=2(p−1)h+4.

For any such p,e with r prime and that final equality, the original σ(N)=2N+2 follows, since (h,p)=1. Also N+1<2r² since 2P−p+1<2F. This gives an equivalence for the whole large-output regime. In particular every r in this regime has v_r(N+1)=1, because its complementary factor 2P−p+1 lies strictly between r and 2r (the lower inequality follows from 2P−p+1>F for p≥5). It is the only odd prime in this regime. This branch occurs at every possible input rank only through the displayed one-parameter cofactor equation. No example of that equation is known.

If only p^e is repeated, h is squarefree and I(h)>2(1−1/p)≥8/5. For p≡1 modulo 4, σ(h)=4[P−(p−1)/2] has 2-valuation 2, so h has at most two prime bases and I(h)≤(4/3)(6/5)=8/5, impossible. For p≡7 modulo 8 its 2-valuation is 3. If h has three primes, all are 1 modulo 4, so I(h)≤(6/5)(14/13)(18/17)<8/5. At smaller rank the previous bound suffices. Hence p≡3 modulo 8. Since an odd weird number has at least six distinct primes (Liddy or the project's separate finite complete audit), v₂σ(h)≥ω(h)≥5. Thus p−1≡2P modulo 16; as P is an odd square, p≡3 modulo 16. In particular no 3,5,7,11,13 or 17 can supply such a shift prime in this one-repeated-block setting.

**Squarefree N.** Every r comes from a singleton. Since h is squarefree with at least three primes, write h−1=(p+1)t, where t=[2h−σ(h)]/2 is a positive integer. Here σ(h) is divisible by 4, forcing t odd. Then v=ut. If t≥3, u≥2 gives

    N+1=u²t r²+u(1−t)r ≥ 12r²−4r.

At t=1, σ(h)=2ur, hence u≥2^(ω(N)−2), so the same bound holds. Consequently each odd r|(N+1) in the squarefree case satisfies 12r²−4r≤N+1. A separate combinatorial argument excluding the formal minimum u=2,t=3 is not known. Its requirements are p=2r−1 prime and h=6r+1 squarefree with σ(h)=2h−6.
