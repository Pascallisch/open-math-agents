# Exact normalized block balance

Let A,B,U,m be positive integers with gcd(A,B)=gcd(U,B)=1 and Bσ(U)=AU+m. For any prime-power block p^a||U write V=U/p^a and set

    G=gcd(A,m),  h=gcd(G,σ(p^a)),  G₀=G/h,
    c=gcd(p−1,B),
    L=[pBσ(V)−A(p−1)V]/G₀.

The director's algebra is correct, with no rational-primitivity assumption. G divides σ(p^a)σ(V), so G₀|σ(V); G₀|A also, making L integral. Reduction mod B, together with gcd(A/G₀,B)=gcd(V,B)=1, gives gcd(L,B)=c. Using (p−1)σ(p^a)=p^(a+1)−1 yields

    (σ(p^a)/h)L=(A/G)V+(m/G)p.

The right-hand side is positive, so L≥c. If a≥3 and p>m, then h≤G and

    c(σ(p^a)−p^a) ≥ p^(a−1) > mp ≥ h(m/G)p.

The exact identity therefore gives

    c p^(2a) < h(A/G) U.

For the fixed 40005 conductor-23 target, A=13335, B=13312 and m=23A. A pure-23 block has a=23^j−1≥22, p>E>m and h=1: every odd output of σ(p^a) is 1 mod23, while no prime divisor of A is. Thus G=A, and the exact identity and bound become

    σ(p^a)L=V+23p,   gcd(L,13312)=gcd(p−1,13312),
    gcd(p−1,13312)·p^(2a)<U.

The output assertion uses that p≢1 mod23, which follows from the exact high-gap character setup. The estimate is simultaneous for all pure blocks and is substantially sharper there than the generic fixed-excess O(√N) bound. It does not bound the complementary V or rule out arbitrarily many blocks.

`check-normalized-block-balance.py` verifies a rational-index example with a=4 and L=c=2, another with the genuinely nontrivial gcd G=h=3, and the exact quotient of the actual lower-endpoint 40005·577 control. These are algebra and parity checks, not target solutions. General fixed-excess square-root bounds have prior literature, as recorded in `literature/dominant-height.md`; broader priority of this exact gcd refinement remains unchecked. The director supplied the normalized identity and h/G strengthening; the earlier weaker high-gap quotient appears in `40005-exact-block-quotients.md`.
