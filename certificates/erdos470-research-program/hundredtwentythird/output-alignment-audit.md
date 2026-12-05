# Alignment and progression-family audit

Both `../hundredtwentysecond/output-alignment.md` and `../hundredtwentythird/infinite-aligned-cores.md` check as stated.

For M_a=5·3^a, P(M₀)={0,1} and the proper-divisor decomposition gives exactly

    P(M_a) = {0,1,5,6}+3P(M_{a−1}).

If the old set A contains 0,1,s−1,s and has no two missing values distance 2, then A∪(A+2)=[0,s+2], including the four endpoint checks. This is exactly the new residue-zero row divided by 3. Holes in residue 1 have the form 1+3u with u in [0,s+1] outside A; holes in residue 2 have the form 5+3v with v in [−1,s] outside A. A cross pair at distance 2 forces u=v+2; interior holes violate the old induction hypothesis, and the two boundary cases use 1,s−1∈A. Therefore every multiple of 3 through s(M_a) is represented and no two holes are distance 2. The recurrence also yields the exact count H_a=2H_{a−1}+2=2^(a+1)−2: each nonzero residue row contains a copy of every old hole plus one new boundary hole. Independent direct bitsets for a=1,…,8 returned 2,6,14,30,62,126,254,510.

For odd N=M_aV with gcd(M_a,V)=1, 3 divides 2N and σ(N), so E is divisible by 3. If 0<E≤s(M_a), the established old proper-sum representation complements to a representation of N. This says nothing about excess beyond that range or about a nonunitary extension that changes old prime exponents.

For the even-a progression family, t=3^a, q≡31 mod60 in ((5t−1)/2,(7t+5)/2), W=5tq and h=q+(3t−5)/2. The bounds ensure s(M)<h<M and h<3q: the only q-divisor ≤h is q, and using it would require the missing old target H. Every extension with all new primes >h preserves this missing value, with old full divisor M also too large. The cited reserved-coin gap lemma's inequalities hold throughout the interval; q≥31 gives I(W)<2. Independently, σ(W)=3(3t−1)(q+1), gcd(2W,σ(W))=6, and h≡6 mod12. Dividing 6σ(WV)−12WV=6h gives precisely

    ((3t−1)(q+1)/2)σ(V) − (5tq/3)V = h/6.

At a=2, q=31, direct arithmetic gives W=1395, h=42, σ(W)=2496, gcd(2W,σ(W))=6 and W deficient. A true solution of the displayed equation with every input base >h yields excess h and hence weirdness; no such solution is asserted.

For the rank estimate, fix 0<ε<1/9 and A=10/9−ε. In this progression family q is uniformly comparable to t and h∼q+3t/2, so I(W)→9/5 and 2/I(W)→10/9 uniformly as even a→∞. Mertens' prime product theorem gives

    ∏_{h<p≤h^A} p/(p−1) → A < 10/9.

For K=π(h^A)−π(h), the first K primes greater than h maximize the saturated index among any K distinct allowed bases. Hence any abundant extension, even with arbitrary exponents, eventually needs more than K distinct fresh bases. This is an asymptotic conclusion within this constructed family, not a claim for general odd weird numbers. The exact equation may have no such extension.
