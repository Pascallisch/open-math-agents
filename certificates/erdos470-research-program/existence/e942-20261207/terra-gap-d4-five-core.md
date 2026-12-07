# A deficiency-four core lane at the literal gap (1,5)

Team Existence, 7 December 2026. This is a symbolic alternative to the shift-one d=6 core and the fixed-H setup, not a witness or a proof that a physical core exists. The generalized gap criterion is the director's, and the necessary δ sieve is independently developed by Nonexistence I. No Posca P22 or Duet C14 search was run.

Let P be odd, with 5|P, 3∤P, and σ(P)=2P−4. The full-divisor subset sums 1 and 5 are consecutive, because the only divisor below 5 is 1. Thus (α,β)=(1,5) has exactly the required width d=4. For a prime q>5 with δ=4q−(2P−4)>0, compute

    r=floor[q(2P−5)/δ],   v=q(2P−5)−δr.                  (1)

If r is prime and r>5q, then N=Pqr is odd weird by the director's literal-gap argument. The remainder v is automatically nonzero: q(2P−5) is odd, δ is even, so v is odd. For P≥5, q>(2P−4)/4>P/5 and thus q is fresh; r>5q>P is also fresh. These facts do not supply P,q or prove r prime.

The core equation itself is highly restrictive. Since P is odd, σ(P)=2P−4≡2 mod4. Hence exactly one prime occurs to an odd exponent; that prime and exponent are both 1 mod4, and every other exponent is even. Thus P≡1 mod4 and δ≡6 mod8, so δ≥6. Also gcd(P,σ(P))=gcd(P,4)=1. For P=5 the wide condition is impossible; every other core has at least **seven distinct prime bases**:

* A one-base P=5^a has deficiency 4 only for a=1.
* With two to five bases, P≥35 and the saturated index is at most (5/4)(7/6)(11/10)(13/12)(17/16)=17017/9216 < 2−4/35 ≤ 2−4/P.
* With six bases, P≥5·7·11·13·17·19=1616615 and the saturated index is at most 323323/165888 < 2−4/1616615 ≤ 2−4/P.

Each contradicts σ(P)/P=2−4/P. The exact positive rational gaps are checked by the replay. The q interval from `terra-general-gap-core-generator.md` becomes

    max(5,(P−2)/2)<q<(12P−25)/20.                            (2)

## An exact Euler-singleton generator

One tractable sublane chooses a square H containing 5², with 3∤H, and one fresh prime t to exponent one. Write S₀=σ(H) and d₀=2H−S₀>0. Then the actual P=Ht has deficiency 4 exactly when

    t=(S₀+4)/d₀                                           (3)

is an integer fresh prime. The Euler condition requires t≡1 mod4. If 13 and 17 already divide H, then t≥29, so a necessary pre-test before division is

    30S₀≥58H−4.                                           (4)

This lane deliberately does not claim to cover a higher odd Euler exponent or a core where 5 is the Euler prime. Two named actual square seeds, each with six distinct bases, are checked in the replay: H=(5·7·13·17·41·43)² and H=(5·7·13·17·41·47)². Both are deficient, satisfy gcd(H,σ(H))=1, and fail (4); their exact (3) quotient has floor 6 and nonzero remainder. These are only two seeds, with no further search or claimed family exclusion.

[Exact replay](terra-gap-d4-five-core.py) · [output](terra-gap-d4-five-core.out). The first unresolved task is a genuine P satisfying the displayed core equation and support, followed by literal prime and gap checks in (1). Independent verification is pending.
