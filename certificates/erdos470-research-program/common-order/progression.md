# An infinite class of forbidden prime powers at excess 22

Let N = 3m² be odd, let 11 be coprime to N and suppose σ(N) = 2N+22. For every prime L ≡ 197 modulo 264 dividing N, the exponent vL(N) satisfies

    vL(N) ≢ −1 modulo L.

There is no bound on m, the number of factors, or the other exponents. This is one of the 80 reduced prime residue classes modulo 264.

Use the integer polynomials C,D with ΦL(X) = C(X)²−L X D(X)² and C positive at positive arguments, constructed in the [common-order proof](README.md). That construction only needs L ≡ 1 modulo 4. Define the two positive factors at X = L by A± = C(L) ± L D(L).

Here L ≡ 5 modulo 8. At X = 1 put U = |D(1)| and V = C(1)/L > 0. Then U²+1 = L V². Squares modulo 4 force V odd. Every odd prime dividing V divides U²+1 and is 1 modulo 4, so V ≡ 1 modulo 4. Squares modulo 8 now give U ≡ 2 modulo 4. Since L ≡ 1 modulo 4, it follows that both A± are 3 modulo 4.

At X = −1 the identity gives 1 = ΦL(−1) = C(−1)²+L D(−1)². Thus D(−1)=0 and C(−1)=±1. As L ≡ −1 modulo 33, both A± have the same residue C(−1) modulo 33. Their Legendre symbols at 3 and 11 multiply to +1, since (−1/3) and (−1/11) are both −1. The modulo-4 factor in quadratic reciprocity therefore gives (−33/A±) = −1.

Each factor contains a prime forbidden from σ(N) by the [square argument](README.md). If L divides vL(N)+1, ΦL(L) divides σ(N), a contradiction. In fact the two factors are coprime. A common prime would be odd, distinct from L, and divide C(L) and D(L). The polynomial identity would make L a repeated root of ΦL modulo that prime, whereas Xᴸ−1 has only simple roots there.

## Any fixed negative quadratic discriminant

In fact C(−1) = −1 for every prime L ≡ 5 modulo 8. Modulo L the identity gives C(X)² = (X−1)^(L−1). Since C is monic, C(X) ≡ (X−1)^((L−1)/2). Euler's criterion now gives C(−1) ≡ (−2/L) = −1 modulo L. Its exact value was already determined up to sign.

Fix any negative fundamental discriminant and let f be its absolute value. Take primes L ≡ 5 modulo 8 and L ≡ −1 modulo the odd part of f. Both A± are −1 on the odd part of f. They are both 3 modulo 4, and their product ΦL(L) is 5 modulo 8 by summing the alternating residues 1 and 5. Hence one is 7 modulo 8. Since 16 does not divide a fundamental discriminant, at least one factor is exactly −1 modulo f and has quadratic character −1. If 8 does not divide f, both factors have negative character.

In particular fix positive E₀ and positive odd squarefree u. Suppose N = u m² is odd, σ(N) = 2N+E₀s², and gcd(N,s)=1. Choose d to be the product of the odd primes dividing uE₀, with empty product 1. Every prime L satisfying L ≡ 5 modulo 8 and L ≡ −1 modulo d is forbidden from dividing vL(N)+1 when L divides N. These primes occupy one reduced residue class modulo 8d, at every cofactor rank.

Indeed the odd part of the conductor of the character of −2uE₀ divides d. A prime q dividing ΦL(L) is odd and coprime to uE₀, since ΦL(L) ≡ 1 at every prime dividing d. If it were to divide σ(N), it would be coprime to s too, by the excess equation and gcd(N,s)=1. The same equation would give (2um/s)² ≡ −2uE₀ modulo q. This forces positive character for every prime factor, contradicting the negative character just proved on one entire factor. This restriction still allows all bases outside the specified class and many exponents inside it. In particular it does not force a contradiction for squarefree numbers.

Team Nonexistence proved the congruence modulo 4 for both factors. Team Existence supplied the evaluation at −1 modulo 33. Team Nonexistence then identified the exact sign at −1 and the extension to all negative quadratic discriminants. The director checked the combined proof, the ramified-prime exceptions and the coprimality conditions, and independently reconstructed the actual integer factors for L=197 and 461 using Newton's identities and quadratic Gauss sums. Run `python -BI progression.py` to verify their exact products, coprimality and both negative characters. Dot's referee review is open.
