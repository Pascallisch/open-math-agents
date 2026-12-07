# E2 balanced unitary splits and the even-g divisor menu

7 December 2026. Independent Terra verification of the director's maximal-menu lemma, followed by an E2 determinant bridge. The supplied quadratic precursor and menu are the director's; prior E2 denominator and Farey constraints are discussed in the other project notes, and no global priority claim is made. No finite scan was run; independent review remains pending.

## The director's maximal menu

Let g>0 be even and H(p)=p²+(1−g)p+1. For odd d≤2g, put Δ=(g−1)²−4. Since 4H(p)=(2p+1−g)²−Δ and 2 is a unit modulo d, a residue p with d|H(p) exists iff Δ is a square modulo d. If a root exists modulo a prime power, that root is a unit because H(0)=1. For each odd prime occurring in the least common multiple of 1,3,…,2g−1, choose a root at the greatest exponent appearing in any admissible d. Its reductions work at all lower exponents. CRT combines the choices into one reduced residue class modulo the product of these selected prime powers. Dirichlet's theorem supplies infinitely many primes p>2g in that class, simultaneously realizing all admissible d as literal divisors of H(p). The modulus 1 case is trivial. No actual divisor-sum equation is asserted.

If g=(x²+16)/2 for even integer x, set d=2g−1=x²+15. Since 4Δ≡−15≡x² mod d and 4 is a square unit modulo odd d, d is admissible. For the CRT primes the two distinct physical divisors 1 and d sum to 2g. They are proper divisors of p²H(p), and the condition p>2g ensures H(p)>1. Therefore, if this same integer happens to have actual excess 2g, it is semiperfect. This does not assert that any CRT prime satisfies the actual σ equation.

For the quadratic precursor with U=p²−gp+g and actual σ(H)=2U, gcd(H,U)=1: H−U=p+1−g and U≡1 modulo H−U (if H−U=0, U=1). Hence gcd(H,σH)=1, forcing *all* prime inputs of H to avoid every complete-block divisor-sum output. Consequently the maximal menu from CRT need not survive the exact equation. For the independent output-character audit, its ramified exceptions, and the g=8 exclusion, see `even-g-quadratic-cross-terra.md`.

As an additional exact-equation filter, assume g≥6 and r is an odd prime with v_r(Δ)=1. If r|H, the square-discriminant identity forces v_r(H)=1, so σ(r)=r+1 divides 2U. If an odd ℓ|r+1 is coprime to g(g−4) and (g(g−4)/ℓ)=−1, this contradicts the prior output-character condition; therefore r∤H. This applies at arbitrary rank and does not assume distinct donors.

## A Farey bridge at actual E=2

Suppose N is odd with σ(N)=2N+2, and choose any complementary unitary split N=AB such that σ(A) is even. Put u=σ(A)/2 and v=σ(B). Then

    u v−A B=1,              B/v < u/A,
    u/A−B/v=1/(A v).                                     (1)

Moreover gcd(N,σN)=gcd(N,2)=1, so both fractions in (1) are reduced: gcd(u,A)=gcd(B,v)=1. Consequently every reduced x/y strictly between these two physical fractions satisfies y≥A+v. This is the classical Farey-neighbor denominator inequality: the positive integers uy−Ax and vx−By sum after weighting to y= v(uy−Ax)+A(vx−By), giving y≥v+A.

The split can be chosen by any selection of whole prime-power blocks with at least one odd exponent in A; B may be square or nonsquare. Thus it applies to balanced subsets and all-blocks-small cases at arbitrary rank and multiplicity. It uses the exact fixed excess, not a relative approximation: the determinant is exactly one. It does not guarantee that a useful low-denominator rational falls between the fractions, nor that a balanced split places 1/√2 there. Those remain the bridge's open steps.

## Both complementary indices cannot exceed √2

For every odd E2 input and every nontrivial unitary split N=AB, **exactly one** of I(A), I(B) exceeds √2. This is a same-excess, rank-free obstruction to a balanced split and assumes no complete or incomplete digit coverage. In particular it applies whenever only partial physical divisors are known.

Their product is 2+2/N>2, so at least one exceeds √2. Suppose both do. Choose A so σ(A) is even (such a side exists), and retain u,v from (1). Then the positive integers X=2u²−A² and Y=v²−2B² satisfy the exact identity

    X Y = 2(uv−AB)² − (2uB−Av)² = 2−t².

Thus t=0 or ±1. If v is odd, t is odd, so t=±1 and X=Y=1. But odd v,B give Y≡1−2≡7 mod8, impossible. If v is even, t is even and t=0. Then A|2uB; gcd(A,u)=gcd(A,B)=1 and A is odd, forcing A=1, contrary to the nontrivial split. This proves the claim. Equality to √2 is impossible for rational indices.

The result excludes a physical split lying in the very narrow overlap where both sides clear √2; it does not guarantee that an arbitrary all-blocks-small input has such a split. In particular it does not turn partial digit coverage into a complete row or decide the E2 equation.
