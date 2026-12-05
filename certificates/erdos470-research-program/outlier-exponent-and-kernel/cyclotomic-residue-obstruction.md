# Cyclotomic output restrictions for the C=231 excess-six lane

Assume the exact cofactor equation

  64σ(t)=77t+1,   gcd(t,1155)=1,

and write t=Kx² with K squarefree. As in `sparse-231-kernel-characters.md`, every odd prime ℓ|σ(t) is coprime to 77Kx and must satisfy (−77K/ℓ)=1. The restrictions below are valid at arbitrary rank and height. They exclude explicitly described input classes, not all solutions.

## General odd successor factors

Let L be any prime divisor of 77K and let q be a fresh prime with

  q≡1 (mod L),   q≡−1 (mod 4·(77K/L)).

For every odd prime v dividing e+1, Φ_v(q)=1+q+⋯+q^{v−1} divides σ(q^e). The value is odd and is 1 mod4. It is v mod L and 1 modulo each other prime divisor of 77K. If v=L, then L|σ(t), contradicting the exact cofactor equation modulo L. If (v/L)=−1, quadratic reciprocity gives

  (−77K / Φ_v(q)) = (v/L) = −1.

Therefore some odd prime factor of Φ_v(q) is inert, also impossible. Thus every odd prime v|e+1 must be a nonzero quadratic residue modulo L. This prime-divisor extension was proposed by the director; this note independently checks the reciprocity and zero cases.

The same construction works for a general nonzero residue u=q mod L, while retaining q≡−1 modulo the other factors and 4. If u≠1, put

  Φ_v(u)=(u^v−1)/(u−1) in F_L;

for u=1 use v. A zero value forces the forbidden output L; a nonzero nonsquare value forces an inert output. When u≠1 has multiplicative order d modulo L, the value is zero exactly when d=v. Otherwise it depends only on v mod d. A square value only passes this single aggregate test; individual factors or other equations may still fail.

## Complete order table at L=7

Assume q≡−1 mod 4·11·K and write u=q mod7. For an odd prime v|e+1, the general test gives:

| u mod7 | order of u | necessary condition on v |
|---|---:|---|
| 1 | 1 | v≡1,2,4 mod7; v=7 is forbidden |
| 2 or 4 | 3 | v≡1 mod3 |
| 3 or 5 | 6 | v≠3 |
| 6 | 2 | no restriction from this one test |

For u=2,4 and v=3 the value Φ₃(u) is 0; for u=1,3,5 it is respectively 3,6,3, all nonsquares. Thus, when 3|e+1, only u=6 passes. For u=2,4 and v≡2 mod3, the values are 3 or5, both nonsquares. For u=3,5 and odd prime v≥5, v is 1 or5 mod6 and the values are 1 or respectively 2,4, all squares. For u=6 every odd geometric sum is 1. This derives the full table without a finite-exponent cutoff.

In the singleton-kernel lane t=r x², r≡19 mod24, so 3∤(r+1). Equation (1) requires 3|σ(t). Therefore some square-base q|x has q≡1 mod3 and 3|(e+1), where e is its exponent in t. If every possible such supplier is constrained to q≡−1 mod 4·11·r and q≠−1 mod7, the entire family is impossible, at arbitrary rank. The condition q≡1 mod3 is independent of the fixed CRT restrictions, so each of the five forbidden mod7 choices contains infinitely many primes. Any surviving construction within this restricted progression must obtain its mandatory supplier from q≡−1 mod7 or leave the progression.

## Checked local controls

For K=67, q=232891 is prime and satisfies q≡1 mod3, q≡1 mod7 and q≡−1 mod4·11·67. The prime 13 divides Φ₃(q) and is inert for −77·67, so q cannot occur to any exponent e≡2 mod6 in an exact solution. Conversely q=8192491 is prime, is 1 mod3 and −1 mod7 as well as −1 mod4·11·67, and

  Φ₃(q)=3·1579·4057·3492397.

All four prime factors split for −77·67. This is a positive **local factorwise** control, not a cofactor solution: it does not check the exact equation or other factors of t.

Run `python3 cyclotomic_residue_control.py`. It checks the residue/order table, trial-primality of the displayed primes, the explicit inert factor and all factors of the positive local control. The order proof above, rather than the finite residue check in the script, supplies the unbounded-exponent conclusion.
