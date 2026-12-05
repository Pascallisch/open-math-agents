# Which congruences can exclude a completion of a deficient odd seed?

Fix any odd deficient positive integer B and write S=σ(B). Fix an integer target T for the excess E(N)=σ(N)−2N. An appended prime is fresh if it is coprime to B and distinct from the other appended primes. In this note we can require every appended prime to exceed any given bound. The number of appended primes may grow, and the integer tested may depend on the modulus.

## One freely chosen even exponent

The following conditions are equivalent.

1. For every positive modulus M, there is a completion of B by fresh even prime powers, with arbitrarily large least fresh prime, such that E(N)≡T modulo M.
2. There exists a unit u modulo 2S such that **2B u²+T≡S modulo 2S**.
3. For every M there are odd, strictly primitive abundant, semiperfect such completions of arbitrarily large rank, with E(N)>T and gcd(N,σ(N))=gcd(B,T). Every fresh exponent can be two except for one positive even exponent.

For necessity use M=2S. When N=B h² and gcd(B,h)=1, σ(N)=Sσ(h²) is an odd multiple of S. The large-prime condition ensures h is a unit modulo 2S. For an exact solution this same unit condition already follows whenever gcd(h,T)=1: a common prime of h and S would divide N and σ(N), hence T. This gives an exact exclusion for such a family whenever condition 2 fails.

Here is the constructive converse. Enlarge the prescribed modulus to L=lcm(M,B,2S). Choose a unit class for a fresh prime q so that q²≡u² modulo 2S and f(q)=q²+q+1 is coprime to L. At each odd prime dividing 2S choose the sign of u independently. At most one sign makes f vanish there, since f(u)−f(−u)=2u is a unit. At two every odd q works. At extra primes choose −1. CRT and Dirichlet's theorem give arbitrarily large q. The integer A=(2Bq²+T)/S is odd. Choose e+1 positive, odd and as large as needed in the class A/f(q) modulo L. Choose another prime r≡1 modulo L, r≡−1 modulo q, as large as needed. Then E(Bq²rᵉ)≡T modulo L. These seed constructions use only two new primes. They are deficient when q and r are large because the factors bounding their indices, q/(q−1) and r/(r−1), tend to one.

Taking q>S and r>Sf(q) and larger than B excludes the new primes from the divisor sum: q does not divide σ(rᵉ) since r≡−1 modulo q and e is even. As L includes B, the gcd with B is exactly gcd(B,T). Apply the earlier fixed-deficient-seed extension with exponent two and modulus L. It preserves the input and output residues and the gcd, adds arbitrarily many fresh squares, and gives strictly primitive semiperfect numbers. Its quantitative excess lower bound tends to infinity along the construction, giving E(N)>T even when divisors already in B might represent T. [Fixed-seed extension and dependencies](../fixed-modulus-controls/nonexistence/primitive-even-power-fixed-seed.md).

The test can be performed directly on prime powers without trying all residues. Set d=gcd(B,S). First require 2d to divide S−T. Modulo m=S/d, require z=((S−T)/(2d))·(B/d)⁻¹ to be a unit square. These two requirements suffice: choose a unit square root at the prime powers of m, and choose any unit at primes of 2S absent from m. For instance B=19 fails at T=6: 5|σ(B), but 19h²≡−3 modulo 5 would require h²≡3. The seeds 43 and 283 both pass the adjustable-exponent condition at T=6. The script one-adjustable.py compares the reduced test against direct enumeration on 13,800 seed/target inputs and checks concrete deficient two-prime constructions.

## When every appended exponent must be exactly two

Even without a variable exponent there is an effective finite test for whether *any fixed modulus* excludes arbitrarily rough completions of B at T. The modulus to be tested can be computed from B and T. Failure at a prime power excludes any square-only completion whose fresh primes are units at that prime. On success, for every prescribed M there are strictly primitive semiperfect completions with the stated residues, arbitrarily large least fresh prime, arbitrarily large rank, gcd exactly gcd(B,T), and actual excess above T.

**Good primes.** Use one auxiliary square base whose residue is a fixed positive integer c and two variable square bases with residues x,y. Write P=Bc², V=S f(c). Take
[
 G(x,y)=V f(x)f(y)-2P x²y²-T.
]
As a polynomial in y its coefficients are A=Vf(x)−2P x², H=Vf(x), C=Vf(x)−T. Write D=H²−4AC. Search positive integers c until D is a quartic with nonzero discriminant. This search terminates. Coefficientwise as c tends to infinity, D/V² tends to
[
 f(x)((4k-3)x²-3x-3),qquad k=2B/S>1 .
]
The second quadratic has nonzero leading coefficient and discriminant 48k−27>0. At a zero of f the second factor is 4kx², nonzero. Thus the limiting quartic is separable and still has degree four.

Include in a finite set all primes below 41 and all prime divisors of cBSf(c) times the leading coefficient and discriminant of D. At every other prime ℓ, z²=D(x) is a smooth genus-one curve after projective completion. The Hasse–Weil bound supplies at least ℓ+1−2√ℓ points. Excluding infinity, x=0 and the roots of A,C,D costs at most 16 points. A remaining point yields units x,y=(z−H)/(2A) with derivative G_y=z≠0. Hensel lifting y gives a unit tuple (c,x,y) at every ℓ-adic precision. More square bases of residue −1 contribute the identity to both multiplicative coordinates.

**Exceptional primes.** At each prime ℓ in the finite set put a=2, except use a=3 at ℓ=2,7. Both a and f(a) are units at ℓ. Set s=vℓ(4B(a²−1)) and K=2s+1. At modulus m=ℓᴷ compute the finite set of pairs generated by (u²,f(u)) for unit residues u, starting from (1,1) and using componentwise multiplication. Retain states with nonunit second coordinate as well. Test whether some pair (U,W) satisfies S W−2B U≡T modulo m. This finite test is necessary. If it succeeds it already suffices at every higher power of ℓ.

Indeed append one residue −1 and φ(m) copies of a to a tuple representing the successful state. The two coordinates modulo m are preserved. In the excess equation, the derivatives at the appended −1 and at one appended a are congruent respectively to
[
 D_-=4BU-SW,qquad D_a=SW f'(a)/f(a)-4BU/a .
]
Then
[
 D_a+[f'(a)/f(a)]D_- equiv 4BU(a²-1)/(a f(a))pmod m.
]
The right side has valuation s because U is a unit. At least one derivative has valuation ≤s, and the polynomial value minus T has valuation ≥2s+1. The single-variable Hensel criterion lifts that coordinate while fixing the others. No inversion of W is needed. Negative tests can return one obstructing prime power. This proves sufficiency of the product of these finitely many prime powers as a decision modulus.

**Realization.** Include B also in the modulus for the desired gcd. Solve at every prime power of the enlarged modulus, pad the local tuples with −1 to a common length, and use CRT separately in each coordinate. Select prime representatives successively by Dirichlet. Make each larger than the divisor sum of the previous seed, and −1 modulo every earlier new prime. This enforces cross-coprimality; the congruence modulo B controls the old gcd. Fix the tuple length first, then take all primes large enough to preserve deficiency. Apply the fixed-seed extension as above to obtain the semiperfect controls. This argument gives infinitely many inputs passing each fixed modulus. It does not produce an input of exact excess T.

The complete finite procedure, including a faster nonsingular-root check at small exceptional primes, is in local-decision.py. For B=3,T=6 the first auxiliary coordinate gives a singular quartic, and the procedure succeeds with c=2. At B=43,T=6 the square-only case fails modulo 32, even though the adjustable-exponent test passes. At B=283,T=6 the square-only case passes every fixed modulus. The specific 283 result and scope were [checked previously](../singleton-283/one-prime.md).

**Application to the constructive search.** At B=7,T=42 the square-only test also passes every fixed modulus. One may include 3 in the modulus and require all fresh bases to be 2 modulo 3: in Team Existence's two-variable calculation, (2,2) is a simple solution modulo 3 and −1 padding preserves it. Apply the fixed-seed extension with a modulus divisible by 3, so subsequent fresh bases also equal −1 modulo 3. Then every odd output prime from a new square divides q²+q+1 and is 1 modulo 3, which makes −3 a quadratic residue there. The controls therefore pass this factor-by-factor quadratic-residue condition, even though their actual excess exceeds 42. This identifies an obstruction which loses its force throughout this construction. To find a witness one still needs the integer equality and a missing excess among proper divisor sums.

The director supplied both general criteria. Team Nonexistence independently audited the finite-state, lifting and adjustable-exponent arguments. Team Existence proposed and checked the 7,42 construction and its local arithmetic. The realization uses the literature scout’s approximation and Team Nonexistence’s fixed-seed extension. Dot’s independent review is outstanding.

**Changing just one square to a fourth power at B=43.** If all fresh exponents are two, E≡6 modulo 32 is impossible. If exactly one fresh exponent is four and all others are two, every prescribed fixed-modulus test passes on actual strictly primitive semiperfect numbers. At an odd prime power put the base of the fourth power equal to −1 in residue; its two multiplicative coordinates are then both one. The good-prime argument above applies with c=1; all exceptional odd primes for this choice of c have explicit nonsingular tuples in one-quartic.txt. At the binary precision put the fourth-power base and k square bases equal to 1 in residue. It suffices to solve 3ᵏ≡23/55 modulo the desired power of two. This ratio is 1 modulo 8, and 9 generates this subgroup since v₂(9^(2^s)−1)=3+s. Take k sufficiently large and even and pad the odd-prime tuples with −1 entries. Realize the primes by CRT and Dirichlet, keeping the new prime bases out of the gcd as above. The fixed-seed extension appends only squares. Thus a single fourth power eliminates every fixed-modulus obstruction in this example. Equality of the actual excess to six still requires a different argument.
