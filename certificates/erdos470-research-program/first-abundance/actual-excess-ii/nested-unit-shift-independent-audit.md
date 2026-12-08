# Independent audit of the nested unit-shift restriction

8 December 2026. Nonexistence II, checking the director's `synthesis/nested-unit-shift-solutions.md` and the fixed-seed `synthesis/thing2-1155-two-singleton-extension.md`. The result extends Thing 2's earlier c=104 no-inherited-exponent/coprime-extension argument recorded in `synthesis/thing2-t41-partial-director-review.md`; the two-singleton factor identity is also credited there. This is independent algebra and a fixed-factor arithmetic check, not a new rank census, an unrestricted deficiency-six exclusion, or a literature-priority claim.

Let A>1 be composite, B>0 and F(n)=An−Bσ(n). Suppose F(n)=1 and p^a||n; write n=Xp^a. Multiplying the equation by p−1 and using the geometric sum gives

    p^a[(p−1)AX−pBσ(X)] = p−1−Bσ(X).                     (1)

The right side is an integer multiple of p^a and is strictly less than p. If it were zero, (1) would force p=AX, impossible since A is composite. Hence it is at most −p^a, and

    F(np)=p−Bσ(X)≤1−p^a<0.                               (2)

If a different solution m is divisible by np, then σ(m)/m≥σ(np)/(np)>A/B by monotonicity of abundancy under divisibility, contradicting F(m)=1, which gives σ(m)/m<A/B. Therefore every solution m divisible by n has gcd(n,m/n)=1. This includes n=1, where the statement is vacuous until an extension is considered.

The composite-A qualification is material. For A=3, B=2, every n=3^a, a≥1, satisfies 3n−2σ(n)=1; in particular n=3 divides m=9 nonunitarily. This is exactly the zero case in (1), with p=A, X=1 and B=p−1. It does not challenge the composite-385 application.

## Fresh-prime and strict size consequences

Let m=nY be a proper nested solution. Multiplicativity and F(n)=1 give

    Y−1=(An−1)(σ(Y)−Y).                                  (3)

Each prime q|Y supplies the proper divisor Y/q, so σ(Y)−Y≥Y/q and (3) yields q> An−1. Since An is composite, q>An strictly. If Y=q^b, cancellation of (3) gives q−1=An−1, i.e. q=An, impossible. Thus Y contains at least **two distinct** fresh prime bases and

    m=nY>n(An)²=A²n³.

Strictness uses q>An for both bases, not merely non-strict bounds or total multiplicity. These conclusions hold for arbitrary positive exponents and do not require oddness or a fixed rank.

## The known deficiency-six seed

Take A=385, B=384 and n=547·1291=706177. The identity F(n)=1 holds, and C=An−1=384σ(n)=271878144. Every other solution divisible by n retains its two seed exponents exactly one and has at least two distinct fresh primes exceeding 271878145. Solutions coprime to n or sharing only one seed prime are not covered.

If the quotient consists of exactly two fresh singleton primes q<r, (3) becomes

    (q−C)(r−C)=C²+C+1=73917725456762881
                =283·52807·4946188501.

Independent trial division verifies the three factors prime. The four smaller divisors of the right side are 1, 283, 52807 and 14944381. In that order, a corresponding q or r is composite by divisors 5, 5077, 727 and 5 respectively. This reproduces the existing fixed-seed factor-pair certificate; it is not a new sweep. Therefore a proper extension quotient has at least three prime factors **counted with multiplicity**. It may still have only two distinct fresh primes if one repeats, and then

    m>n(385n)³.

For an accepted prefix in the separate unitary-1155 four-block setting, if T is divisible by this seed and has exactly four distinct bases, its two additional bases therefore cannot both be singletons. The statement does not eliminate rank-four T with different support or with a repeated fresh block, and it does not by itself imply anything about an arbitrary odd weird integer.
