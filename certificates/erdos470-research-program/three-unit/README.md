# Many large primes are necessary in an excess-six construction

Let N = 3m² be odd with σ(N)=2N+6. Write N=3ᵃ∏tᵉ, where t runs over its other distinct primes. In the following results all e are positive and even, their sizes are unrestricted, and no bound is assumed on how many t there are.

* If every e+1 is divisible by 3, at least **161,003,074** of the t exceed 10¹⁰.
* If every e+1 is a positive power of 3, at least **8,281,660,810,294,864** of the t exceed 10¹⁸.

If a number of either form solves the equation, it is odd weird. Its abundance is six and the proof below excludes the prime 5. A representation of six by distinct odd positive divisors would have to be 1+5. Taking complements of subsets of proper divisors exchanges a representation of six with one of N. Existence outside the excluded scopes remains open.

## The distinguished prime

We have σ(N)=6(m²+1). Its 3-adic valuation is one, and its only possible prime divisor that is 3 modulo 4 is 3 itself. For any t≡1 modulo 3 the valuation of σ(tᵉ) at 3 is v₃(e+1), by lifting the exponent. For t≡−1 modulo 3, σ(tᵉ)≡1 modulo 3, and σ(3ᵃ)≡1 as well. Consequently there is exactly one prime r≡1 modulo 3 with 3 dividing its exponent successor. That successor contains only one factor 3. The factor Φ₃(r)=r²+r+1 is divisible by 3 exactly once. Its other prime factors must be 1 modulo 4, so Φ₃(r)≡3 modulo 4 and r≡1 modulo 4. Hence r≡1 modulo 12. The value 37 is impossible since 7 divides Φ₃(37). Thus r=13 or r≥61.

Every other t with 3 dividing e+1 is 2 modulo 3. It cannot be 1 modulo 4, since then its Φ₃(t) would be 3 modulo 4 and coprime to 3. All these other primes q therefore satisfy q≡11 modulo 12 and no prime 7 modulo 12 divides Φ₃(q). If r=13, also 13∤Φ₃(q), since gcd(N,σ(N))=3. These conclusions about the primes with 3 dividing e+1 hold even when there are additional primes with other exponents.

## When every successor is a power of three

For any odd prime t different from 3, the 3-free unit of σ(t^(3ʲ−1)) is 1 modulo 3. For t≡−1 this follows by summing alternating terms. Otherwise each factor Φ₃(t^(3ⁱ)) is 3 modulo 9 since its argument is 1 modulo 3. The 3-free unit of σ(3ᵃ) is also 1. As the right side has 3-free unit 2 when 3 divides m, it follows that 3∤m and a=1. The valuation budget then gives exactly exponent two at r.

Write Y=∏qᵉ and P=∏σ(qᵉ) over the other primes. The equation is

    2A P = 1 + r²Y,     A=(r²+r+1)/3.

At least one q is necessary by the index bound (4/3)(13/12)<2. In fact

    v₃(r−1) > k = min v₃(q+1).

For the proof set h=min(k,v₃(r−1)) and d=3ʰ. Each y=qᵉ equals 1 modulo d. The identity

    2σ(qᵉ)−1−qᵉ = (q+1)²(1+q²+⋯+q^(e−2))

gives 2σ(qᵉ)≡1+y modulo d². Since 2 is invertible there and products of two increments y−1 vanish, multiplication gives 2P≡1+Y modulo d². Also A−r²=−(r−1)(2r+1)/3 is divisible by r−1. The difference between the two sides of the equation is consequently congruent to 2A−1−r²=−(r−1)²/3 modulo d². If h=v₃(r−1) this has valuation 2h−1 and is nonzero. Thus r≡1 modulo 9. Together with r≡1 modulo 12 and the exclusion of 37, this gives r≥73.

There is a further coupling among the q. Put bq=(q+1)/3ᵏ modulo 3, c equal to the count of nonzero bq and S equal to their sum. Then c+S²≡0 modulo 3. Indeed qᵉ−1≡3ᵏbq modulo 3^(k+1) since e≡2 modulo 3. The right-hand side of the single-block identity divided by 3^(2k) is bq² modulo 3, since e/2≡1 modulo 3. Expanding 2P−1−Y to second order and dividing by 3^(2k) gives Σbq²−½Σ_{i<j}bi bj. The r terms introduce zero modulo 3 by the strict inequality just established. Twice this expression equals c+S² in the field of three elements.

## Finite sieve and index bound

Write I(h)=σ(h)/h. In the power-of-three case the index of 3r² is at most (4/3)(1+1/73+1/73²). The other factors must therefore have combined log-index exceeding log(5329/3602). In the broader case the core index is below (3/2)(13/12) for r=13 and below (3/2)(61/60) for r≥61. The required remaining log-indices exceed log(16/13) and log(80/61) respectively.

Each q contributes log I(qᵉ)<1/(q−1). The first program enumerates q≡11 modulo 12 through 10⁹ by a segmented sieve. It drops every q for which Φ₃(q) has a prime divisor 7 modulo 12 up to 10,000. In the r=13 computation it also drops the roots modulo 13. The independent C++ program enumerates ordinary primes first and tests the geometric sum directly. The retained sets are supersets of the possible q. Each reciprocal is rounded upward to units of 10⁻¹⁵.

| Finite sieve | Count | Upper sum of 1/(q−1) |
|---|---:|---:|
| General | 4,425,407 | 0.183209627332145 |
| With 13 in the core | 3,687,794 | 0.160368033019823 |

## Bounding the unenumerated primes

For x<q≤y above 10⁹, a finite Selberg sieve gives an explicit upper bound on the harmonic sum. Here are the weights and error term so the bound can be checked without a prime-distribution estimate. Use the progression q≡11 modulo 12. For every prime p≥5 forbid the zero residue. At primes p≡7 modulo 12 also forbid the two distinct nonzero roots of X²+X+1. These are the two elements of order three modulo p. In the r=13 case also forbid both roots at 13. Write w(p) for the resulting count, and extend w multiplicatively on squarefree numbers coprime to 6. With d restricted to such numbers up to a level L<x, put

    f(d)=w(d)/d,  h(d)=∏w(p)/(p−w(p)),  G=Σh(d),  B=Σw(d).

The count A(x,y) is at most (y−x)/(12G)+B². To see this, use the majorant (Σ λd)² at each integer, summing over d at which every prime divisor detects a forbidden residue. Take λ₁=1. At an admissible prime the majorant equals one. Expanding, the main quadratic form is Σλd λe f(lcm(d,e)), since the progression and the forbidden conditions have density f(lcm(d,e))/12 by the Chinese remainder theorem.

Put zl=Σ_{l|d}λd f(d). The main quadratic form is Σ zl²/h(l) because 1/f(g)=Σ_{l|g}1/h(l). Set zl=μ(l)h(l)/G. Möbius inversion gives λ₁=1 and the main form is 1/G. More explicitly, |λd| is Σh(k) over k≤L/d coprime to d, multiplied by ∏_{p|d}(1+h(p))/G. This is at most one by including in G every product of such k with any divisor of d. The count in any individual residue class has absolute error at most one, hence the total error is at most Σ w(lcm(d,e))≤B².

Partial summation gives the upper bound

    Σ_{x<q≤y} 1/(q−1) ≤ log((y−1)/(x−1))/(12G) + B²/(x−1).

The intervals and their chosen levels are listed in the three JSON files. All arithmetic bounds are rational. One program uses directed rounding and log(10)<2.303. The second independently generates squarefree products, verifies the exact weight sums, and uses upper and lower logarithmic power series. If the remaining positive log gap after y is g, the number of distinct q>y must be strictly greater than yg, since each contributes at most 1/y. The independent verification gives the following bounds.

| Case | y | Required distinct q>y |
|---|---:|---:|
| Every e+1 is a power of 3 | 10¹⁸ | 8,281,660,810,294,864 |
| Every e+1 is divisible by 3, r=13 | 10¹⁰ | 161,003,074 |
| Every e+1 is divisible by 3, r≥61 | 10¹¹ | 2,361,924,625 |

Direct prime enumeration ends at 10⁹. The analytic estimate covers the remaining intervals through 10¹⁸. The unrestricted-rank problem also allows exponents whose successors are coprime to three.

## Reproduction

    python -BI sieve.py 1000000000 10000 > billion.json
    python -BI sieve.py 1000000000 10000 thirteen > billion-thirteen.json
    c++ -std=c++17 -O3 -Wall -Wextra -Werror audit.cpp -o /tmp/erdos470-three-unit-audit
    /tmp/erdos470-three-unit-audit 1000000000 10000 > billion-audit.txt
    /tmp/erdos470-three-unit-audit 1000000000 10000 thirteen > billion-thirteen-audit.txt
    python -BI selberg.py pure > selberg.json
    python -BI selberg.py thirteen > selberg-thirteen.json
    python -BI selberg.py large > selberg-large.json
    python -BI audit_tail.py
    python -BI local_checks.py

Team Nonexistence derived the ternary-unit reduction. The director found the cross-prime budget, the coupling of valuations at r and the other bases, and the three size bounds. Team Nonexistence separately checked the local expansions and replayed the Selberg certificate. Team Existence is using mixed exponents in complementary constructive searches. Dot's independent referee review is open.
