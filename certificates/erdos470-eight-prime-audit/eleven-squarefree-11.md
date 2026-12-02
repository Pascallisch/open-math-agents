# The prime 11 in the squarefree eleven-factor case

If an odd weird number is squarefree, has exactly eleven prime factors and is divisible by 105, then **11 divides it**. Both verifiers below exhaust all eight possible larger prime positions under the assumption that 11 is absent. The result covers arbitrarily large final primes.

    python3 -IB check_eleven_squarefree_11.py
    python3 -IB audit_eleven_squarefree_11.py

The exclusion of odd weird numbers through ten prime factors implies that every proper divisor of a hypothetical example is deficient. A perfect or abundant proper divisor would already be semiperfect, and its representation would scale to the whole number. For any prefix m containing 3, 5 and 7, let S=σ(m), D=2m−S and G=gcd(S,2m). Since m is odd and divisible by 3 and S is divisible by σ(105)=192, both every positive later deficit and the completed excess E are 6 modulo 12. Both are also divisible by G when all new primes are distinct from the prefix. [Exclusion through ten factors](TEN.md)

Suppose 11 is absent and p is the smallest of the eight new primes. The eight consecutive primes starting at p maximize their possible abundancy multiplier. At p=73 even this largest choice is deficient, with 2n−σ(n)=1,163,388,119,899,530. Monotonicity leaves 15 possibilities for p, starting at 13 and ending at 71.

For each prefix the verifiers certify a subset-sum interval [L,T−L] in the proper divisors, where T=S−m, and check the eligible small excesses below L. Let g be the ordering gap, A=T−2L+1 and B=min(A,⌊(m+A)/g⌋). When (g+1)A≥gm, the established interleaving argument allows the next prime through B. At each enlarged prefix v the corresponding prime limit is at least Bv/m. An abundant completion from a deficient prefix v with h remaining primes requires its next prime to be smaller than 2hv/D(v). These inequalities are the same as in the earlier three-block certificate. [Interval extension and interleaving](NINE.md) · [Three-block criterion](ten-squarefree.md)

With r slots remaining, if GB≥2(r−1)m every first prime through B is covered. Otherwise, when GB≥2(r−3)m, certificates check the first two deficits. For primes p≤B, only D(mp)<K₁ or D(mpq)<K₂ can interrupt the argument, where K₁=⌈2(r−1)m/B⌉ and K₂=⌈2(r−2)m/B⌉. The first inequality is linear in p. For the second, write δ=D(mpq)>0. Then

    (Dp−S)(Dq−S) = S(S+D)+Dδ.

Both factors are positive and q>p. If neither interruption occurs, the first three primes fit the relevant limits. Thereafter G suffices for each new prefix, since at most r−3 primes remain. The searches visit every exceptional first prime and every prime above B still allowed by abundance. Primes that interrupt one certificate may be certified at a later prefix.

The first traversal uses packed divisor lists and the project's signed integer-pair solver. It certifies 990 packed prefixes, three additional interleaving intervals, and 1,187 three-block windows, including 406 prescribed two-prime deficit equations. The separate replay builds prefix profiles using the individual-factor verifier, uses interleaving throughout, and scans candidate primes directly. Specifically, it tests whether (S(p+1)+δ)/(Dp−S) is an integer exceeding p, using G∣δ and δ≡6 modulo 12. It certifies 993 first-prime windows and 1,187 three-block windows, making 150,640 individual deficit tests. Both traversals close every branch without a terminal factor search.

Codex prepared and replayed this calculation for Pascal Wallisch, building on the team's divisor-subset interval certificates.
