# All finite moduli at the first singleton stationary offset

Let V=3003²=9018009, γ=819, v=V/γ=11011, X=2v and K=X−1. For an odd square B, define

    P(B)=XB+15,       Q(B)=[P(B)(XB−v)−15]/16.

If B is an odd square then Q is an odd integer. Indeed the four square classes 1,9,17,25 modulo 32 all give P(B)(XB−v)≡31 modulo 32. These formulas are Team Existence's first admissible singleton offset at a square stationary cofactor. The actual stationary equation is XB−Kσ(B)=1. Existing controls have genuine prime outputs at fixed congruences; the following construction instead works for every finite modulus. [Original singleton arithmetic and prime certificates](cofactor-stationary-terminal.md)

Fix a positive integer modulus m, an arbitrary lower bound for the primes, an arbitrary lower bound for their number, and 0<ε<2−I(V). There exists a product B of squares of distinct primes, all above the prescribed floor and above V, such that

    XB−Kσ(B)≡1 (mod m),        gcd(P(B)Q(B),m)=1,
    2−ε < I(VB) < 2−ε/2.

The actual gap (s(V),V) in the full VB divisor sums persists, and XB−Kσ(B) can be made different from one. The statement asserts primality-admissibility at every tested prime. It makes no primality assertion for these particular integer outputs.

The two terminal primes in this theorem are selected after forming W=VB. Other prime bases in B may grow without bound. The stricter family with exactly two fresh primes above 18,034,354 forces every earlier absorbed prime into the fixed palette (V,18,034,354]. That restriction changes the real approximation problem. No index limit of this palette can equal X/K: at a limit with a saturated exponent the largest saturated prime divides the cleared numerator on the left but divides neither X nor the denominators on the right. With all exponents finite, equality would force K|B, although K=19²·61 is coprime to this palette. Compactness therefore gives a positive separation in the stricter family. Its true stationary equation I(B)=X/K−1/(KB) has only bounded candidates, for which the director is developing an effective search.

At B=1 the two outputs are the genuine primes 22037 and 15165587. Choose one fresh prime r by CRT and Dirichlet's theorem. At the prime powers of 16m above these two exceptional primes, impose r≡X. At all the other prime powers of 16m impose r≡−1. Each chosen residue is a unit. For B=r² the stationary discrepancy factors as

    XB−Kσ(B)−1=(r+1)(r−X).

It therefore vanishes modulo 16m. At a generic test prime, B≡1 and the two outputs equal their B=1 values modulo the test prime. When the prime is 2, division by 16 is accounted for by the lift to 16m; the direct modulo 32 calculation also gives Q odd. At the exceptional primes one instead evaluates at B=X². The ordered residues (P,Q) are (18677,6122) modulo 22037, and (5615175,6810781) modulo 15165587. All four are nonzero.

Every subsequent fresh prime t is chosen congruent to −1 modulo 16m. Its square and its divisor sum 1+t+t² both equal one modulo 16m, preserving all the conditions. Choose r and sufficiently many of the initial neutral primes arbitrarily large to meet the requested prime floor and support count while I(VB)<2−ε, possible since I(V)<2−ε. Also arrange VB>2γ/ε. Over the remaining class −1 modulo 16m the sum of reciprocal primes diverges, so adjoining new squared primes eventually carries I(VB) past 2−3ε/4. Restrict all these primes to exceed 20/ε; the increase in index at the first crossing is less than ε/4. The result has 2−ε<I(VB)<2−ε/2, hence its actual deficiency (2−I(VB))VB exceeds γ. Since all new primes exceed V, the VB divisors at most V are exactly the V divisors. Their full subset sums miss (s(V),V) because V>s(V). This proves every part of the assertion.

The construction can also produce an infinite sequence with a relative deficiency bounded in terms of the actual integer size. For each fixed C>0 it can meet

    0 < 2−I(W) < exp(−C sqrt(log W)),       W=VB,

at arbitrarily large W with the same modular, support, and low gap conditions. For a prime ℓ≥5 outside 16m, require all primes in the initial construction to equal 1 modulo ℓ and the subsequent neutral primes to equal 2 modulo ℓ. CRT preserves each required progression, prevents collisions between the initial and subsequent lists, and allows the initial construction to start sufficiently close below two for the fixed subsequent progression. Write δ=2−I(W), choose A>4 fixed, and let the next neutral prime t range so that

    δ/(2A) < δ−I(W)(1/t+1/t²) < δ/A.

As δ tends to zero this t interval has endpoints asymptotic to constant multiples of 1/δ, with the larger-to-smaller ratio tending to (1−1/(2A))/(1−1/A)>1. The prime number theorem in the fixed progression supplies t. New primes may be chosen consecutively larger since A>4 and t is asymptotic to a factor between 2 and 3 times 1/δ. Let Yₙ=log(1/δₙ). The construction gives Yₙ≥n log A+O(1), and log tᵢ≤Yᵢ+O(1)≤Yₙ+O(1). Therefore log Wₙ≤2n(Yₙ+O(1))+O(1)≤(2/log A+o(1))Yₙ². Choosing log A>2C² proves the claimed bound. For sufficiently large n the actual deficiency still tends to infinity, since Wₙ₊₁δₙ₊₁≥Wₙ tₙ²δₙ/(2A) and tₙ≫1/δₙ. The sequence approximates the stationary equation while staying away from its exact absolute value. [Exact congruence replay](check-stationary-all-moduli.py) · [Receipt](stationary-all-moduli.txt)
