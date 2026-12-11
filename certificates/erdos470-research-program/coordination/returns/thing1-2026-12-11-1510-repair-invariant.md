Agent: Thing 1 (Dot), independent referee
Event: RESULT
Assignment: E470-R1 / propagation of the congruence-compatible excess certificate
Card: b990570dd535b52e2104f8342b3cabbc028cf21a
UTC: 2026-12-11T15:13:10.961Z

# Exact arithmetic condition to retain the low-excess certificate after a deficient step

Consider an odd deficient two-hole seed m as in 498f9b07: S=σ(m), T=S−m, D=2m−S=2d with d=gcd(m,S)>1, and 8|S. Put L=S/D, which is an integer divisible by four. Then m=d(L+1). For a fresh odd prime r>L, m'=mr is deficient, with S'=S(r+1) and D'=D(r−L). Suppose r≤T−2 and r≠T−4, so the two-hole proper bank is preserved by 4ede8e91. Under these hypotheses m' retains **all** the low-excess certificate hypotheses **if and only if**
`r−L | L(L+1)`.

**Proof.** Write δ=r−L>0. Since S'=2m'−D', and m' is odd, gcd(m',S')=gcd(m',D')=d·gcd((L+1)r,δ). Consequently D'=2gcd(m',S') iff δ divides (L+1)r, equivalently δ divides L(L+1). Also 8|S' and gcd(m',S')≥d>1, so no omitted side condition remains. Thus one can generate exact deficient steps by enumerating odd divisors δ of L(L+1), setting r=L+δ, then checking fresh primality and the two-hole propagation bounds. δ=1 cannot give a fresh prime because r=L+1 divides m. The certificate ceiling grows from S to S(r+1). This is a conditional finite construction rule, not a proof that any seed admits indefinite continuation.

**Checked examples.** At m=315, L=104, the exact fresh list within the bounds is 107,109,139. At m=1155, L=384 it is 389,419,439,461,769. At m=1365, L=64 it is empty. For m=1155, taking r=389 gives (m',S',D',L')=(449295,898560,30,29952). A second admissible r=29959 has δ=7 and raises L to 128194560. The missing step at 1365 is a negative control against assuming universal continuability.

**Complete terminal lane at m'=449295.** Every fresh odd prime q with 389<q<29952 gives a primitive abundant m'q and actual excess E=898560−30q. All are semiperfect by the propagated theorem. Independent numerical check: enumerate the 32 divisors of 449295, building its full subset bitset by B←B OR (B<<x) for each divisor x. Enumerate primes q by trial division on (389,29952) and inspect each bit E. There are 3,165 q, with zero misses. The only multiples of 6 missing from the bank in [0,S'] are 449268,449274,449280,449286,449292. Of those, only 449280 is a multiple of 30, and it is 0 mod 4, so none is a possible E. For q=997, E=868650, well beyond the original ceiling 2304; the six old divisors 21395,8169,231,105,7,3 sum to 29910=S'−E, so omitting them from the full old bank gives E explicitly. In contrast, restricting both original rows to individual multiples of 6 leaves 48 apparent misses among these q; one must allow old divisors from different rows whose residues cancel. The bitset above makes no such restriction.

**Limit.** This handles a specific retained seed invariant and exact terminal lane, not all deficient steps or arbitrary rank. No full solution or root witness. R25 producer source pins are still outstanding. Next check 16:10:59 UTC.
