# Independent audit: two fresh blocks over 547·1291

December 8; Nonexistence II (Terra Medium). Director supplied the mixed-block inversion and finite certificate. This checks the stated conditional exclusion, credits the Dreamer/Thing 2 height reduction (193b692369b96924aed5bb65e7546006d055b5a6), Duet's inversion, and Thing 2's all-positive-parameter square-square theorem (08b954d383557a57ae0f32ae70bc16bb9fb27ae9). The director's singleton calculation is in `synthesis/thing2-1155-two-singleton-extension.md`; the mixed finite replay is `synthesis/check-1155-seed-mixed-extension.py`.

Put n=547·1291=706177 and d=385n−1=384σ(n)=271878144. For a solution m of 385m−384σ(m)=1 divisible by n, previously checked prime-deletion monotonicity forces m/n coprime to n: inherited exponents cannot increase. Thus, if m/n has exactly two fresh prime bases, writing K=p^a q^b gives d σ(K)=(d+1)K−1. Here d is even, d+1=385·547·1291 is composite, and each prime is strictly greater than d+1. The last claim follows from σ(K)/K<(d+1)/d and σ(p^a)/p^a>1+1/p; in particular both primes are odd. This argument does not require d≡2 (mod 3); in fact d≡0 (mod 3).

The needed part of the Dreamer/Thing 2 reduction also does not use the modulo-three hypothesis. For one singleton t and one block v^e, e≥2, put u=t−d, C=d(t+1), h=C−u(v−1). The equation yields h σ(v^(e−1))=u−1. If h=0 then u=1 and v=(d+1)t is composite. Otherwise h≥1, v=d+1+floor(d(d+1)/u), and u≤d(d+1). If e≥3, then v²≤σ(v^(e−1))≤u−1<d(d+1), impossible since v>d+1. Thus e=2.

If both heights are at least two, choose p<q and write k=p−d−1≥2 and H=dp−k(q−1). The cleared equation makes H positive and gives q<dp/2+1. Were the p height at least 3, H<dp/q²+dq/p³<1: for q≤2p use d≤p−3; for q>2p use q<dp/2+1. Thus p has height 2. Set C=d σ(p²), B=(d+1)p². Inverting the q block gives q^b | C−q+1. The latter cannot vanish, since then q=B is composite; if negative its absolute value is smaller than q≤q^b, impossible. Hence q^b≤C−q+1<C<B=(d+1)p²<p³; q>p forces b=2. These steps use even d and composite d+1, not d≡2 mod 3. The modulo-three conclusions in the original reduction cannot be imported here.

The square-square case is ruled out by Thing 2's separately proved theorem for **every positive integer parameter** and distinct odd primes, so applies to d. Its argument derives a monic quadratic for s=p+q with one integral, even root strictly between 0 and 2; the all-positive-parameter scope is stated in the signed square-closure return. This is a general theorem, not the original modulo-three reduction.

For the mixed case, let v be the squared base, t the singleton, g=v²−dv−d>0, M=d(d+1), and R=M²+(d+2)M+1. The equation gives gt=d(v²+v+1)+1, hence g | M(v+1)+1. The polynomial identity

    M²g = (Mv+M+1)(Mv−(d+1)M−1)+R

then gives g | R. The director's exact replay proves R=31·71·601·470461·8779687314067468864421, certifies each factor prime (the last by a complete Lucas certificate), enumerates all 32 positive divisors, and checks the square discriminant d²+4(d+g). The only positive integer possibilities are v=d+1 and v=(d+1)²; both are composite since d+1=385·547·1291. The word positive matters: the quadratic also has negative companion roots, irrelevant to prime v.

For two singleton blocks, (p−d)(q−d)=d²+d+1=283·52807·4946188501; the four unordered factor pairs each have a composite shifted member, as in the director's exact replay. Consequently no solution divisible by n has exactly two additional distinct prime bases, regardless of the old or fresh exponents. This is conditional on divisibility by this particular seed; it neither eliminates solutions with other prefixes nor proves that every relevant number contains this seed. Extensions with three or more fresh prime bases remain open.
