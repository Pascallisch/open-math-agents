# Excess four: order-four donors and shared-donor control

7 December 2026. This independently reconstructs the director's same-E order-four amplification and extends it by the directed-cycle observation. The geometric-sum/element-order machinery and the earlier E4 restrictions are prior work. This note is a conditional necessary analysis, not a solution; independent external review is outstanding.

Use the exact dominant-even-block E4 branch from `e4-dominant-even-cross-terra.md`:

    N=p²H,  H=p²−p+1=q^b∏_{r≠q}r^{c_r},
    σ(H)=2U,  U=(p−1)²+1,  p≡1 mod 24,
    q≡1 mod 48, b≡1 mod 16, every c_r positive and even.

Here q is the unique odd-height H-prime. Every odd prime divisor of U is 1 mod 4 and is coprime to N. These facts use the actual E=4 and the exact equation, not just a formal index limit. The prior independent calculation shows every prime output by its **own** block is a quadratic residue at that block's input base.

## Order-four amplification

For every odd ℓ|U, the congruence U≡0 mod ℓ yields (p−1)²≡−1, while H=p²−p+1≡p−1 mod ℓ. Thus

    ord_ℓ(H)=4.                                                  (1)

Suppose ℓ|σ(s^e) for some H-block. The order of s mod ℓ divides e+1, including order 1 when s≡1 mod ℓ. If e is even, ord_ℓ(s^e) has odd order. If s=q and e=b, v₂(b+1)=1 and ord_ℓ(q^b) has 2-height at most one. Hence that supplier's own contribution cannot produce (1). Some DIFFERENT H-block r^c must satisfy

    v₂(ord_ℓ(r^c))≥2,   v₂(ord_ℓ(r))≥v₂(c)+2.                (2)

This remains true if ℓ divides several block outputs; r cannot itself supply ℓ, but ℓ or another supplier may be shared across different receivers. For every odd ℓ|σ(q^b), r≠q. The odd integer (q+1)/2>1 supplies such an ℓ, so H necessarily has another prime base.

Let k=min_{r≠q}v₂(c_r)≥1. Applying (2) to every odd Euler-block output gives ℓ≡1 mod 2^{k+2}. Since (q+1)/2 and σ(q^b)/2 have only such prime factors,

    q≡b≡1 mod 2^{k+3}.                                         (3)

For any odd r, r^{2^k}≡1 mod 2^{k+2}. Thus H≡1 mod 2^{k+2}, and H=p²−p+1 with p odd yields

    p≡1 mod 2^{k+2}.                                           (4)

On the all-1-mod-12 side of the earlier dichotomy, the even exponents are divisible by four, so k≥2; hence q≡1 mod 96 and b≡1 mod 32. All conclusions permit arbitrary H-rank and depend on its actual k.

## A necessary directed cycle

Choose, for each H-block s^e, one odd prime ℓ|σ(s^e); for q use its odd part, which is >1. Draw an edge s→r for a different block r supplied by (2). Every vertex has an outgoing edge, so the finite directed graph contains a cycle of length at least two. If an edge labeled ℓ enters r, then ℓ cannot also divide σ(r^c), because that would give the r-block's own order 2-height at most one. Therefore two consecutive edges in a cycle cannot carry the same ℓ. The cycle needs at least two distinct odd output primes, and H at least two bases. Nonconsecutive edges may share a label, and the same ℓ may serve several receivers: the cycle does not supply a matching or a rank lower bound beyond two.

## A 5-output support condition

If p≡3 or 4 mod 5, then 5|U. The q-block cannot supply 5 because all its odd output primes are 1 mod 8. Some different even-height block s^a||H must supply it. As a+1 is odd and the multiplicative order modulo 5 divides 4, it must be 1; hence s≡1 mod 5 and 5|a+1. All H-bases are 1 mod 3. Therefore

    s≡1 mod 60, a≡4 mod 20  if s≡1 mod 4;
    s≡31 mod 60, a≡4 mod 10 if s≡3 mod 4.                   (5)

In the all-1-mod-12 branch, only the first case occurs, forcing an additional s≠q. This is a conditional support reduction; it does not exclude either residue class of p.

## Genuine local shared-donor family

Let f(X)=X²−X+1. The primes 7,43,151 are all 7 mod 12, and f has simple roots 3,7,33 modulo them, respectively. Hensel-lift each root to a root modulo r⁵, perturb it by r⁴, and combine the resulting residue classes with p≡1 mod 24 and p≡3 mod 25 by CRT. The class is coprime to its modulus, so Dirichlet gives infinitely many primes p with

    7⁴||f(p), 43⁴||f(p), 151⁴||f(p),    5||[(p−1)²+1].

Their actual marked blocks obey

    σ(7⁴)=2801,   σ(43⁴)=3500201,   σ(151⁴)=5·104670301,

with the displayed non-5 factors prime and 1 mod 4. Also (5/7)=(5/43)=−1. Thus the SAME actual output prime 5 is supplied by the marked 151⁴ block and has the nonresidue character required at both marked 7 and 43. The primality and factorizations are finite exact controls; Dirichlet only supplies the surrounding primes p.

This is a local input/output and norm-congruence control: the remaining factor of f(p) and its divisor sum are uncontrolled, and the full equation σ(H)=2U is not asserted. It demonstrates why distinct donor labels cannot be assumed from these local congruences, not that the complete E4 system has a solution.

## Reciprocal-mass spread and its limitation

Let u=P⁻(H) and V=P⁺(H) tend along a hypothetical sequence with u→∞. Since H=Φ₆(p)≥u, p→∞ and

    I(H)=2−2(p−1)/H→2.

All H-bases are 1 mod 3. Mertens in that fixed progression and the upper bound I(r^c)<r/(r−1) give V≥u^{4−o(1)}. On the all-1-mod-12 branch, the same argument in one of four reduced classes gives

    V≥u^{16−o(1)}.

No density assumption on the selected primes is made; the selected mass is bounded by the full progression. This specializes the previous fixed-progression reciprocal-mass inequality in `supply-at-unbounded-rank.md`. It imposes growing multiplicative spread but is not a contradiction, does not apply when u stays bounded, and does not force different nonresidue donor primes.

## A local directed two-cycle

The order-four graph also has a genuine local two-cycle, so the mere existence of that cycle does not contradict the visible prime and norm congruences. Put L=104670301, a prime 5 mod 8, with σ(151⁴)=5L. Choose a prime q in the reduced CRT class

    q≡1 (mod 48·151),  q≡2 (mod 5L),  q≡112 (mod 113²).

Dirichlet gives infinitely many q, which may be chosen outside any finite forbidden set. Then 113||σ(q), 151∤σ(q), and the exact modular check

    ord₁₁₃(151)=112,   38⁵⁶≡−1,   38¹⁶≡30 (mod 113)

shows that 151⁴ contributes order 4 modulo 113. The q-block contribution has order 2 there. In the reverse direction, 5||σ(151⁴) and ord₅(q)=4, so q is the order-four receiver for that output. Also (q/L)=(2/L)=−1, the global E4 quadratic character required at L because L≡5 mod 8.

For any such sufficiently large q, choose a prime p by a second Hensel/CRT/Dirichlet construction with

    p≡1 (mod 48),  p≡3 (mod 25),  p≡16 (mod 113²),
    q||Φ₆(p),   151⁴||Φ₆(p),   L||[(p−1)²+1].

The Φ₆ roots modulo q and 151 exist and are simple because both primes are 1 mod 3; impose exact valuations by perturbing their Hensel roots at the next power. A root of −1 modulo L exists since L≡1 mod 4; lift it and perturb once to give exact L-valuation one. All CRT residues are units, including p=16 mod 113². Thus the actual prime p has q and 151 at the indicated exact heights in H=Φ₆(p), while U=(p−1)²+1 has 5||U, 113||U and L||U. The selected actual block outputs have the same valuations at 5,113,L, and give the local cycle

    q --113→ 151 --5→ q.

The remaining prime factors of q+1, H and their outputs are uncontrolled. In particular σ(H)=2U is not asserted, and this construction supplies neither an E4 input nor an odd weird number. It is an exact local countercontrol to any attempted proof that the director's directed-cycle property alone is impossible.
