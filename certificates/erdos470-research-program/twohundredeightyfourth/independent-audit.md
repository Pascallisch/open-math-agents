# Audit: variable fixed seeds for prescribed congruences

Fix K≥1, a unit a modulo K, and b with gcd(a+1,K)|b. Fix also any desired prime floor and proper-deficiency cutoff D. The construction below checks algebraically, conditional on the R277 fixed-progression finite-difference tuning and dense-shell/cofactor-fold lemmas. All seed choices, K and the even tail height e=3^j−1 are fixed before the scale R tends to infinity. The resulting examples are strictly primitive abundant and semiperfect, with growing actual excess; no exact-excess or weirdness conclusion follows.

## Two seeds and coprimality

Choose h≥1 solving (a+1)(h+1)≡b (mod K). Dirichlet's theorem gives a fixed sufficiently large prime P≡a (mod K); choose P>h+1 and beyond the desired floor and 2D. Then choose a fixed prime r≡1 (mod KP), also beyond that floor, 2D and P+1. Put A=P r^h. Since r≡1 modulo K and P,

    A≡a (mod K),
    σ(A)=(P+1)σ(r^h)≡(a+1)(h+1)≡b (mod K),
    σ(r^h)≡h+1 (mod P).

Thus P∤σ(A) because 0<h+1<P, and r∤σ(A) because r>P+1 and r∤σ(r^h). Hence gcd(A,σ(A))=1. Choosing P and r sufficiently large also makes I(A)<4/3.

Use tail primes p in the single fixed reduced class −1 modulo lcm(3,K,rad(A)), all above σ(A), all seed primes and the requested floor, at fixed height e=3^j−1. Since e is even,

    p^e≡σ(p^e)≡1 (mod K),
    σ(p^e)≡1 (mod every prime dividing A).

No seed prime divides a tail Euler factor, and no tail prime divides σ(A), because the tails exceed σ(A). For a tail Euler factor, 3 does not divide σ(p^e), as p≡−1 (mod 3). Any other prime divisor either would divide e+1=3^j in the p≡1 case, or sees p of nontrivial 3-power order and is 1 modulo 3. All tail bases are 2 modulo 3, so none divides another tail Euler factor. Therefore gcd(N,σ(N))=1. The congruences of A pass unchanged to N=A∏p^e:

    N≡a,       σ(N)≡b,       E≡b−2a (mod K).

The condition gcd(a+1,K)|b is needed for this particular two-seed choice; it is not asserted to be necessary for all possible constructions.

## One seed and arbitrary excess digits

To realize an arbitrary b with N≡1 (mod K), choose h≥1 with h+1≡b (mod K), and a fixed sufficiently large prime r≡1 (mod K). Then A=r^h is coprime to its divisor sum, A≡1 and σ(A)≡b modulo K. The same fixed tail construction applies, taking the modulus to include rad(A). Thus E≡b−2 (mod K) can be arbitrary. Any compatible finite set of prescribed digits of E−2 is specified by one congruence modulo a sufficiently large power of the digit base and is therefore covered.

For any fixed nonzero formal target E₀, choosing every seed and tail base above |E₀| additionally makes gcd(N,E₀)=1. This is a finite-prime avoidance condition, not an assertion that the actual excess equals E₀.

For formal E₀=2 and any unit a, the two-seed choice h=1 realizes b≡2(a+1), and hence E≡2 (mod K), without restricting a beyond gcd(a,K)=1. A congruence at 2 is not exact excess 2.

## First crossing, deficiency and actual semiperfection

The fixed seed A is deficient, so the R277 finite-difference tuning applies with target log(2/I(A)) in place of the singleton target. The modulus and seed may be large but are fixed. For fixed e it produces tail exponents e and log-index surplus in (1/(4R^e),1/(2R^e)), with Ω(R/log R) order-one shell bases. Each tail one-occurrence deletion loses >2/(3R^e), and each seed one-occurrence deletion loses a fixed positive amount. Consequently the resulting N is strictly primitive abundant, and every proper U satisfies d(U)≥U/(6R^e) for large R.

For small U, at most O(log U/log R) tail bases occur. More quantitatively, if log U≤cγR^γlog R, the tail log-index is at most 2c, and I(U)≤I(A)e^{2c}<3/2 for a sufficiently small fixed c. Above that threshold the normalized bound yields d(U)≫U/(log(2U))^{e/γ}. Taking all prime bases above 2D gives d(U)>D in the small-U regime; the large-U lower bound tends to infinity. The constants depend on the fixed seed/progression and e, and the rank tends to infinity with R.

The order-one tail shell is disjoint from the fixed seed and has a proper-divisor center. Its proper cofactor contains A and is deficient by strict primitivity. The existing cofactor fold therefore covers the actual E: the lower endpoint is polynomial in R, while E>N/(2R^e) and log N=Ω(R); the deficiency identity supplies the upper endpoint. Hence the constructed examples are genuinely semiperfect. Chebyshev plus the shell gives log N=Θ(R), so E/N=Θ((log N)^{−e}) for fixed e.

## Stronger local-pair classification for 8|M

The proposed classification also checks. Let 8|M, gcd(a,M)=1, and b be a residue modulo M. The necessary and sufficient local conditions for the seed-and-tail construction are:

1. if b is odd, a is a square modulo M;
2. if b≡2 (mod 4), a≡1 (mod 4);
3. if b≡4 (mod 8), a≢7 (mod 8);
4. if 3|M and a≡2 (mod 3), then b≡0 (mod 3).

Necessity follows for any odd N, not only for these controls. Odd σ(N) forces N square. If v₂σ(N)=1, the unique odd-exponent base is 1 modulo 4, so N≡1 modulo 4. If v₂σ(N)=2, either there are two odd-exponent bases, both 1 modulo 4, or one such base, which cannot be 7 modulo 8 because its σ-block would already have 2-adic valuation at least 3. At 3, N≡2 requires some 2-mod-3 base to have odd exponent, making its divisor sum divisible by 3.

For sufficiency first build A₀≡a with gcd(σ(A₀),M)|b. A final neutral seed r^h has r≡1 (mod M) and can adjust σ by h+1. Choose h+1 solving σ(A₀)(h+1)≡b (mod M) and also h+1≡1 modulo every earlier seed prime. The latter conditions are compatible by CRT because all earlier seed primes are chosen outside M. Pick r≡1 modulo M times their product and larger than σ(A₀). This preserves coprimality of the seed with its divisor sum.

* **b odd:** choose A₀=P². At each odd ℓ|M, choose a square root of a modulo ℓ^v whose Φ₃ value is a unit. Opposite roots cannot both solve Φ₃=0 modulo an odd ℓ; at ℓ=3 use the root −1 modulo 3. The 2-adic Φ₃ value is always odd. CRT combines the choices, so σ(A₀) is a unit modulo M. Since b is odd and 8|M, the neutral h is even.
* **b≡2 mod 4 or b≡4 mod 8:** choose A₀=P Q², with P Q²≡a. For each ℓ≥5, choose Q so Q²≢−a and Φ₃(Q)≢0 modulo ℓ; at most four unit residues are excluded, and ℓ=5 has no Φ₃ roots. At ℓ=3 take Q≡−1, and if a≡−1 modulo 3 choose Q² modulo 9 away from −a; this makes v₃(P+1)≤1, compatible with b divisible by 3. At 2, every odd Q has Q²≡1 modulo 8, so P≡a modulo 8. The stated conditions make v₂(P+1) no larger than v₂(b).
* **b≡0 mod 8:** choose A₀=P Q. At each ℓ≥5 choose P,Q≢−1 with PQ≡a; only P=−1 and P=−a are forbidden among units. At 3, choose both 1 modulo 3 if a≡1; if a≡2 choose P≡2 modulo 9 and Q≡1 modulo 3, giving exactly one factor of 3 in σ(A₀). At 2, if a≡1 modulo 4 choose P≡1 modulo 4, making both output valuations 1; if a≡3 modulo 4 choose P≡3 modulo 8, making the output valuation sum 3. Thus gcd(σ(A₀),M)|b.

Dirichlet's theorem and CRT realize these unit residue choices by sufficiently large distinct seed primes. Choose the second seed prime congruent to 1 modulo the first and larger than the first seed's divisor sum: its singleton Euler factor is 2 modulo the earlier prime, and its square Euler factor is 3 modulo that prime, which is >3. Choose the neutral r as above and larger than the previous divisor sum. These choices ensure gcd(A,σ(A))=1. Taking each base still larger makes I(A)<4/3, after which the already-audited R277 tuning, all-proper-divisor deficiency bounds and genuine semiperfection apply.

The local constructions were also exhaustively checked as algebraic residue controls for M=8,16,24,32,40,48,56,72,120,168 by `python3 first-abundance/variable-seed-local-check.py`. This finite check is not the proof of the general classification and does not construct exact excesses. The local conditions classify congruence pairs realized by this family; they do not settle odd weird numbers.
