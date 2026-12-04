# Two singleton suppliers at the first quartic scale of excess two

Let (N) be odd, with σ(N)=2N+2. Let an odd prime r divide p+1 and q+1 for distinct exact prime factors p and q of exponent one in N. These hypotheses imply r²|σ(N), and N is weird since 2 is absent from its divisor subset sums. This note concerns the limit as r tends to infinity along this particular supplier pattern. The director and Nonexistence handle general supplier powers independently.

Write p=ur−1, q=wr−1 and T=N/(pq). Then T=zr−1 since pq≡1 modulo r. The positive numbers u,w,z are even and pairwise distinct. Equality between two of them would either identify the two primes or put an exact singleton in its complementary factor. Expansion modulo r² gives k=(u+w+z)/r a positive even integer. With d(T)=2T−σ(T), the exact equations read

    N=(ur−1)(wr−1)(zr−1),       uw d(T)=2[z(u+w)−k].

If N/r⁴ is bounded while r increases, the two smaller coefficients and k are bounded. Indeed, their product is bounded by a constant times uwz/(u+w+z), while the three coefficients are at least two. Also one coefficient is at least 2r/3. Pass to a subsequence fixing the two smaller coefficients and k. Exactly one coefficient grows linearly. If w grows, d(T)=2z/u+2(zu−k)/(uw), so the integrality of d(T) forces d(T)=2z/u and k=uz. Thus q=pT−2 and σ(pT)=2pT−2. The limiting value of N/r⁴ is (uz)²≥64. Interchanging the singleton primes covers the other growing-supplier case.

If z grows, the limiting value is kuw, T=kr²−(u+w)r−1 and

    uw/2 divides k[(u+w)r−1]−(u+w)².

Up through value 56 there are ten possible (u,w,k), after u<w. The exact finite congruence test in quartic_two_singletons.py enumerates all reduced r classes modulo lcm(72uw,5), enforcing integrality, gcd(N,σ(N))=1 at 2,3,5, and square residues modulo 8,9,5 when d(T) is odd. Three-prime trial exclusions apply once the primes exceed five. Only (2,6,4) survives. In particular the lower limit for this supplier pattern is at least 48. No existence at the endpoint follows. The value 56 also fails directly since it would give the square T=2(r−4)²−33, impossible modulo 9. Above 56, any further accumulation value is at least 64, since all the products are multiples of 8.

## Constructive equation when the limiting coefficient is 48

The surviving triple forces r≡1 mod 3, so put r=6v+1. Define

    U=12v,    p=U+1,     q=3U+5,     T=U²−5,
    σ(T)=4(72v²−8v−1).

For any integer v≥1 at which r,p,q are prime and the displayed σ equality holds, N=pqT is odd weird at excess two. The factors are coprime since T≡−4 mod p and 9T≡−20 mod q. Conversely every solution on this coefficient row gives these conditions. The associated three-prime geometry has a positive control v=1, giving (r,p,q)=(7,13,41), T=139 and actual σ(T)=140 versus 252 required. A larger control is v=238, giving (1429,2857,8573), T=67411·11² and actual σ(T)=8965796.

We have T≡3 mod8 and ν₂σ(T)=2. Thus T=t x², with exactly one odd-exponent base t, t≡3 mod8 and its exponent b≡1 mod4. Indeed a 3 mod4 odd-exponent base must occur, and consumes both binary valuations. As T≡1 mod3, t≡1 mod3. Each prime dividing T, away from 5, splits in Q(√5) because U²≡5. If 5|U then 5∥T, impossible by t≡3 mod8. Every odd unramified prime of σ(T) also splits in Q(√22), since 2(3U−2)²=9σ(T)+44. In particular 5∤σ(T). The exceptional t cannot be −1 mod5 since t+1|σ(T). Consequently t≡91 mod120. Every prime in x is ±1 mod5 so x²≡1 mod5; then U²≡1 mod5 and primality of U+1 forces U≡1 mod5.

In fact (U−2)²+2t x²=3σ(T)/2. At every odd prime l|σ(T) with l∤6t, the class −2t is a nonzero square, since l∤T follows from gcd(N,σ(N))=1. At 3 the same symbol is +1. At 11|σ(T) the first square identity forces 3U≡2 mod11, hence t x²≡4 mod11 and (t/11)=1. At any odd l|t+1 it follows that both 2 and 11 are squares mod l. The exceptional case l=11 cannot occur there, since (−1/11)=−1. These conditions raise the first admissible prime t to 1051 before Pell tests.

The director proved that every odd prime L|b+1 is 1 mod8. Since b+1 is even, Φ_L(t) and Φ_L(−t) both divide σ(t^b). Every prime of the first has t a square, hence −2 a square, giving product ± classes 1 or 3 modulo 8. Its value is 2L−1 mod8, so L≡1 mod4. For the second, −t is a square and therefore 2 a square at every prime divisor. Its value 3L−2 mod8 is 1 or 7, excluding L≡5 mod8. This argument allows l=L, since only the identity t^L=1 or (−t)^L=1 was used. In particular b≡1 mod16 and either b=1 or b≥33. If 11^e exactly divides T, every L|e+1 is 1 mod4. For each l|Φ_L(11), both 11 and 22 are nonzero squares, so 2 is a square, whereas Φ_L(11)≡2L−1 mod8. Thus 4|e.

## Rank, height and the fixed-prime computation

At every genuine solution I(T)=2−(32v−6)/(144v²−5)>2−1/(4v). Bound its index using the product of a/(a−1) over the smallest allowable bases a>5, a≡±1 mod5. The threshold 7/4 first requires rank 164. All but one exponent are even, so at rank k the product of the smallest k−1 eligible primes squared, multiplied by the kth prime, bounds T below. The first pass gives v at least 468 digits. The exact second comparison forces rank ≥1370 with last eligible prime 24851. Hence T has at least 10708 digits, v at least 5353 and N at least 21416, using N>3T². These are row-specific bounds.

For an exceptional t≤20000, first retain all primes 91 mod120 such that 121∤t+1 and every odd prime of t+1 is 11 or splits under the 22 character. This initial list has 28 entries, including cases excluded by the strengthened two-character test. In O=Z[√t], the positive norm-one unit ε generates the totally positive units, and norm −1 is impossible mod4. Certified PARI bnfisintnorm gives all norm-5 representatives up to units. Norm 5 gives positive real and conjugate together after an overall sign adjustment. Every U is therefore the rational part of αε^n for one of the representatives with positive rational part, at some n∈Z. Four t have no norm-5 orbit. The remaining 24 t give two orbits each. For each orbit the second program enumerates its full period modulo each tested integer m, projects surviving exponents to gcd(period,720720), and intersects these supersets. The prime tests require U+2,U+1,3U+5 nonzero modulo each odd trial prime, justified by the established lower bound. None of the 48 intersections survives. These two-character and cyclic restrictions impose no height or multiplicity cutoff.

The complementary square-part inverse takes any positive odd x. If t∤x, put X=x², A=σ(X), d=2X−A. The target gives the positive identity 3d(t+1)=6X+8U−18. Hence d>0 and

    3d U²−8XU−3A(X−5)−12X=0,       t=(U²−5)/X.
    Z²=(16+18d)x⁴−9d(d+6)x²+45d².

The quartic is squarefree for all positive integer d, since its quadratic discriminant in x² is 9d²(9d²−252d+4), nonzero modulo 9 after removing 9d². The constant term is nonzero. Effective integral hyperelliptic bounds therefore give only finitely many x at any prescribed d. If t|x its prime is among the factors of x and one tests directly. Posca has priority on direct v or t>20000 searches. The Existence team's complementary square-part generation chooses x first.

    python quartic_two_singletons.py
    gp -fq quartic48_pell_orbits.gp
    python quartic48_pell_sieve.py

[Coefficient and rank tests](quartic-two-singletons.json) · [norm orbits](quartic48-pell-orbits.txt) · [complete local eliminations](quartic48-pell-sieve.json)


A second replay uses continued fractions (LMM generalized Pell solver), normalizes both signs of each seed to the fundamental positive-unit interval and compares the full set to PARI's certified norm representatives. Modular tests are then enumerated by the rational-coordinate recurrence U(n+2)=2A U(n+1)−U(n), where A is the rational part of the fundamental unit; their exact periods are joined by generalized CRT with no common period cap. All 48 orbits close and the shifted positive inverse recovers v=238.

    python verify_quartic48_pell.py

[Independent exact CRT and positive control](quartic48-pell-independent.json)
