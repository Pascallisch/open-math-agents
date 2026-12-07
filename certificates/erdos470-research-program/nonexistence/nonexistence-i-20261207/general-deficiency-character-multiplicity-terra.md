# Odd deficiency: output-character multiplicity with ramification

7 December 2026. Independent continuation of the director's general actual-deficiency program. The elementary odd-deficiency output character is due in this form to the previously cited Shnoudi result; see `literature/unitary-deficiency-characters.md`. This note makes the forbidden-output and ramification hypotheses explicit. No finite D census was run. Independent review pending.

Let D>0 be odd, z>1 odd, H=z² and σ(H)=2H−D. No condition gcd(D,z)=1 is imposed. For every odd prime ℓ∤D, if ℓ|σ(H) then ℓ∤z and 2z²≡D modℓ. Hence

    ℓ|σ(H), ℓ∤D  ⇒  (2D/ℓ)=1.                            (1)

Call ℓ **forbidden** if (2D/ℓ)=−1. Such an ℓ never divides σ(H), including when other primes ramify. If r^a||z and r≡1 modℓ for a forbidden ℓ, then σ(r^{2a})≡2a+1 modℓ, so ℓ∤(2a+1). More generally, for r≠ℓ with ord_ℓ(r)=t>1, the exact geometric sum says t∤(2a+1). This is a physical input-block statement; it does not force any given input residue class to occur.

For example, every odd D≡31 mod105 has (2D/3)=(2D/5)=(2D/7)=−1. Thus if an actual r|z satisfies r≡1 mod105, then 2a+1 is coprime to 105. The lengths 3,5,7,9 are all excluded, so a≥5. As r is odd and r≡1 mod105, r≥211; hence H≥211^10. No assertion is made that such a square exists or that this input class is forced.

## Arbitrarily large conditional multiplicity, infinitely many D

Fix A≥2 and let P be the product of all odd primes ℓ≤2A−1. For each ℓ choose a nonzero residue for D modℓ with (D/ℓ)=−(2/ℓ), and choose D≡1 mod8. CRT plus Dirichlet gives infinitely many prime D in the resulting reduced progression. For each such D, every ℓ|P is forbidden by (1). Therefore, for every actual square of that deficiency and every physical input r|z with r≡1 mod P,

    v_r(z)≥A,       H≥(2P+1)^(2A).                         (2)

The bound for r uses P odd and r odd, so r−1 is a positive even multiple of P. This is uniform in the number and heights of all other inputs and holds even if D divides z. It is conditional on the residue-class input; it gives no unconditional exclusion of the deficiency or existence of a candidate.

## When D and z are coprime

If gcd(D,z)=1, no prime divisor of D divides σ(H). Let C=8 rad(D), and define the quadratic character χ(n)=(2D/n) on integers coprime to C. All prime factors of σ(H) satisfy χ=1. If a physical r|z also has r≡1 mod C and a=v_r(z), then

    gcd(2a+1,C)=1,    χ(2a+1)=1.                            (3)

Indeed σ(r^{2a})≡2a+1 mod C and its prime outputs are all unramified and χ-positive. The use of 8 rad(D), rather than only the fundamental conductor, also records primes appearing to even exponent in D. In particular, for odd D≡1 or4 mod15, χ(3)=χ(5)=−1, so (3) forces a≥3; this is a different input-progression condition from (2).

## Ramified primes and actual controls

For ℓ|D, the equation gives ℓ|σ(H) iff ℓ|z. Put d=v_ℓ(D), t=v_ℓ(z). If d<2t then v_ℓσ(H)=d; if d>2t then v_ℓσ(H)=2t; if d=2t cancellation may increase the valuation and must be computed from the residual units. Thus the unramified character cannot simply be applied to ℓ|D.

A literal ramified control is z=195, H=38025, σ(H)=73749=3·13·31·61 and D=2301=3·13·59. Both 3 and 13 divide z and D and occur once in σ(H), as predicted by d=1<2t. The other outputs 31,61 satisfy (2D/ℓ)=1. This is an actual deficient square, not an E2 or least-weird witness.

A separate literal control prevents overstating a single forbidden-prime implication: z=11, H=121, σ(H)=133=7·19 and D=109. Here (2D/5)=−1 and the input r=11 is 1 mod5, yet v₁₁(z)=1 is allowed because 2a+1=3 is not divisible by 5. Both actual output primes satisfy (2D/ℓ)=1. Thus a forbidden prime yields a modular restriction on the odd block length, not a blanket v_r(z)≥2 without further hypotheses.

## Coupling to the actual E2 odd part

Suppose additionally that N=qz² has actual excess 2 with q a fresh prime, and m=oddpart(q+1). The exact singleton neighbor argument in `e2-singleton-oddpart-terra.md` gives z≤2Dm+1. Combining this with (2), any physical r≡1 modP forces

    Dm≥(r^A−1)/2≥((2P+1)^A−1)/2.

Thus any independent upper bound on Dm below this threshold eliminates the candidate. For odd D≡31 mod105 and r≡1 mod105, the explicit A=5 bound gives Dm≥209113601025. Neither the forbidden-character criterion nor the E2 identity alone forces this input class or bounds Dm, so the unrestricted E2 problem remains open.
