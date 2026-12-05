# An unbounded 2-adic obstruction for the even-terminal inverse

Let q be an odd prime, b≥2 even, z positive and even, and

  H=z(1+q+⋯+q^b)−q,  σ(H)=2(zq^b−q+1).

These are necessary equations for the corresponding excess-two inverse. No primality, size or search bound on H is assumed, and the conclusions below do not require freshness q∤z.

## Sum-of-two-squares restriction

If q≡1 (mod 4) and z≡2 (mod 4), then H≡1 (mod 4) and ν₂(σ(H))=2. Under these conditions H has no prime ℓ≡3 (mod 4) to an odd exponent; equivalently H is a sum of two squares.

Indeed, if such a prime occurs to odd exponent e, then σ(ℓ^e) is divisible by 4: pair successive terms, each pair containing a factor 1+ℓ. This single Euler block consumes all of ν₂σ(H)=2. Every other Euler block must be odd, which forces all other exponents even. Thus H≡ℓ^e≡3 (mod 4), contradicting H≡1 (mod 4).

## A complete unbounded congruence-class exclusion

No inverse solution exists when simultaneously

  q≡5 (mod 12),  b≡2 (mod 6),  z≡2 or 14 (mod 36).

The first condition gives q≡−1 (mod 3) and q≡1 (mod 4); the third gives z≡2 (mod 4). Thus the sum-of-two-squares restriction applies. Let m=b+1, an odd multiple of 3. Write q=−1+3t. The binomial expansion gives q^m≡−1 (mod 9). Since q−1 is a unit mod 9,

  (q−1)H=z(q^m−1)−q(q−1)≡−2(z+1) (mod 9),

using q(q−1)≡2 (mod 9). If z≡2 or 5 (mod 9), which is equivalent to the two displayed z classes when z≡2 (mod 4), the right side is divisible by 3 but not 9. Hence ν₃(H)=1, contradicting the even-exponent requirement for 3.

In particular z=2 is ruled out for every prime q≡5 (mod 12) and every b≡2 (mod 6), including b=2, with no upper bound on q or b. This does not settle the other congruence classes or the existence question.

Two arithmetic controls: (z,b,q)=(2,2,5) gives H=57, σ(H)=80 versus required 92; (14,2,5) gives H=429, σ(H)=672 versus required 692. Both have ν₃(H)=1, H≡1 (mod 4), and actual σ(H) divisible by 8.
