# Audit: finite local decision for a fixed deficient seed

Let B be a fixed positive odd deficient integer, S=σ(B), and T any integer. Consider finite products B∏q_i² with distinct appended primes q_i taken above an arbitrarily prescribed floor. The director's proof gives an **effectively computable finite modulus M\_*** such that the following are equivalent:

1. For every M and every floor, some such product has excess congruent to T modulo M.
2. Such a product exists modulo M\_* once its appended primes are required to be units at the primes of M\_*.

When these conditions hold, the chosen seed can be extended to actual strictly primitive abundant semiperfect integers of arbitrarily large rank preserving each requested congruence, with gcd(N,σ(N))=gcd(B,T) and actual excess >T. The local square bases may all be made arbitrarily rough, but the fixed B is not changed. The equivalence is conditional on the standard Hasse, Hensel and Dirichlet theorems and the prior [fixed-seed extension theorem](primitive-even-power-fixed-seed.md). It is a decision procedure, not a general positive answer for all B,T.

## Good primes

For a positive auxiliary integer c put P=Bc², V=S(c²+c+1), and f(x)=x²+x+1. The quadratic in y

    G(x,y)=V f(x)f(y)−2P x²y²−T

has discriminant D_c(x). Dividing D_c by V² and sending c→∞ gives

    f(x)[(4k−3)x²−3x−3],      k=2B/S>1.

The two quadratics are separable and coprime over Q: their discriminants are −3 and 48k−27>0, and their resultant is 16k²≠0. Its leading coefficient 4k−3 is nonzero. Thus the quartic discriminant and leading coefficient of D_c are nonzero for all sufficiently large c. Search positive c until this is verified exactly; the search must terminate.

Declare bad the primes below 41 and all prime divisors of 2cBSf(c)·lc(D_c)·disc(D_c). This finite set is effectively computed. At every other ℓ, the smooth projective curve z²=D_c(x) has genus one and Hasse gives at least ℓ+1−2√ℓ>20 points. Excluding x=0, zero leading or constant coefficient of the quadratic in y, zeros of D_c, and points at infinity costs at most 2+4+4+4+2=16. A surviving point gives nonzero x,y and a nonzero y-derivative. The dummy c is also a unit at ℓ. Hence the unit tuple (c,x,y) lifts to every ℓ-power. The arbitrary good-prime solution need not have its f-values units; that is harmless unless the prime divides B, and those primes are already bad.

## Bad-prime finite test

For a bad ℓ put u=3 when ℓ=2 or 7, and u=2 otherwise. Both u and f(u) are ℓ-adic units. Let

    s=v_ℓ(4B(u²−1)),   K=2s+1.

Work in (Z/ℓ^K)². Begin at (U,V)=(1,1), and close under multiplication by (a²,f(a)) for every unit a. This is a finite directed reachability problem. Crucially V itself is **not** required to be a unit. The test succeeds exactly when a reachable state satisfies

    S V−2B U≡T (mod ℓ^K).                                            (1)

Necessity is immediate. For sufficiency append a coordinate −1 and φ(ℓ^K) coordinates u. Both state multipliers are 1 modulo ℓ^K. If the current products are U,V, the corresponding coordinate derivatives are

    D₋=4BU−SV,   Dᵤ=SV f′(u)/f(u)−4BU/u.

Their weighted sum is 4BU(u²−1)/(u f(u)), whose valuation is exactly s because U,u,f(u) are units. Therefore one derivative has valuation at most s even when V is nonunit. Equation (1) has valuation at least 2s+1, which is strictly greater than twice that derivative valuation. Generalized Hensel lifts that one coordinate while retaining all coordinates as units, to any requested precision. No bounded tuple-length assumption is needed.

Take M\_* to be the product of ℓ^K over the bad set. Global success modulo M\_* implies every local reachable-state test; conversely the local tests can be padded by −1 to equal length and joined by CRT, yielding a solution at any requested collection of prime powers. Failure at some bad ℓ is an obstruction to **unit** square bases beyond ℓ, not a claim about a square factor with base exactly ℓ.

## Actual primes, gcd and excess

For a requested M enlarge it by B. Choose the finitely many local tuples at its prime powers and pad them with −1. CRT and Dirichlet choose distinct prime representatives above M, B, T and any desired floor, adding q_i≡−1 modulo every previously chosen fresh base and choosing q_i>σ(the previous seed). Because previous fresh bases exceed M and B, the CRT moduli are coprime. This makes every new base coprime to the complete new divisor sum. The enlargement by B gives σ(seed)≡T mod B, hence its remaining gcd with the original B is gcd(B,T). A finite number of sufficiently large selected primes preserves deficiency.

The fixed-seed theorem then appends arbitrarily many fresh squares, preserving both residues and the exact seed gcd, and makes a strictly primitive abundant semiperfect extension. Its construction yields E(N)>N/(2R²) and a growing dense shell whose product dominates every fixed power of R; therefore E(N)→∞ along that family, so E(N)>T eventually. This step uses the quantitative growth in the extension theorem, not merely semiperfectness or a prime floor, since B may itself have small divisors.

## One adjustable even exponent: a separate elementary equivalence

If one fresh base is allowed an arbitrary **even** exponent and all other fresh exponents remain two, the director's further criterion is equivalent to a single finite quadratic congruence:

    there is a unit u mod 2S with 2B u²+T≡S (mod 2S).                (2)

Necessity follows by testing modulus 2S: the fresh cofactor is a square and its divisor sum is odd. For sufficiency, enlarge M to L divisible by B and 2S. Choose a prime q in CRT classes with q²≡u² mod 2S and f(q) a unit at every prime of L. For each odd ℓ|2S choose either u or −u, since f(u)−f(−u)=2u is a unit mod ℓ; at extra primes choose −1. At 2, f(q) is always odd. Dirichlet makes q arbitrarily large and coprime to L.

Now A=(2Bq²+T)/S is an odd integer. Since L/S is even and f(q) is a unit modulo it, choose a positive even exponent a with f(q)(a+1)≡A mod L/S. Choose a fresh prime r≡1 mod L and r≡−1 mod q. The seed Bq²r^a has the desired excess modulo L, can be made deficient, has no new common divisor-sum factors, and has gcd with its divisor sum gcd(B,T). The fixed-seed theorem supplies arbitrarily high-rank strictly primitive semiperfect extensions, all further bases squared. Again E>T is obtained from its quantitative construction.

For B=43,S=44,T=6, u=5 satisfies (2) modulo 88, despite the exact-square-only obstruction modulo 32. An explicit deficient coprime-index seed is 43·181²·4351601²⁶, with excess congruent to 6 modulo 3784=43·88. This example needs the adjustable exponent; it is not a counterexample to the all-squares obstruction.

## Finite controls and scope

The independent checker verifies sample quartic discriminants, BFS reachability, a case where only the padded u-derivative is a unit and a lift to the next precision, the quadratic criterion examples, and the explicit 43 seed. It also checks the nonunit exemption: for B=1,T=0, unit squares cannot solve mod 3, while allowing base 3 gives N=3²·7² with excess −141≡0 mod 3. This does not count as an arbitrarily rough unit solution. [Checker](check-fixed-seed-local-decision.py) · [Receipt](fixed-seed-local-decision-check.txt).

Prior notes established many particular fixed-kernel controls and the general fixed-seed extension; this generic finite-modulus decision and the one-adjustable-exponent criterion are the director's current deductions. No historical-priority claim is made.
