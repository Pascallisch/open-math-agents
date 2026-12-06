# Odd cyclotomic divisors constrain the entire half-index

Use Thing 2's independently source-preserved setting: a deficiency-six core
`H=105 p^a U²` with p odd prime, a positive odd exponent, gcd(p,105U)=1, gcd(U,105)=1, and `σ(H)=2H−6`. Let `m=(a+1)/2` and `T=105U²`. Since 192=σ(105) divides σ(H), H≡3 mod32 and p≡3 mod8. The block identity gives `σ(p^a)|2(T−3p)`. In particular H is odd even if that was not assumed separately.

Thing 2 analyzed the even divisors h of m via the odd part of p^h+1. The director's new result uses the **odd divisors h of m**, producing restrictions even if a≡1 mod4.

## Odd divisors of m

For any odd h|m, (p^h+1) divides σ(p^a), by factoring the geometric series with 2h dividing a+1. Its two-adic valuation is exactly two. Remove any factor of three too, writing (n=(p^h+1)/(4·3^b)), (b=v₃(p^h+1)). Then n is coprime to 2,3,5,7,p: for 5 and 7 use σ(H)≡−6 modulo those primes. From the block identity T≡3p mod n, hence (U) is coprime to n and ((35/n)=(p/n)).

Reciprocating 7 and p contributes the same sign because p≡3 mod4, while 5 contributes none. Thus
[
(n/5)(n/7)=(n/p)=(3/p)^b.
]
The two characters of 3 modulo 5 and 7 are both −1, so restoring 3^b and 4 changes neither product. If b>0 then p≡−1 mod3, and p≡11 mod12 gives (3/p)=1. Consequently for **every odd h|m**

    Legendre(p^h+1,5) · Legendre(p^h+1,7) = +1.

The convention for n=1 makes the same proof apply there. No unsupported statement about actual cores is deduced from this necessary character.

## Exact classification of these finite character restrictions

For 3∤m, the odd divisors h of m are determined for this test modulo 12. Requiring h=1 leaves the following table, with the allowed classes of h shown.

| p mod 5 | p mod 7 | allowed odd h mod 12 when 3∤h |
|---:|---:|---|
| 1 | 2 or 4 | 1,5,7,11 |
| 1 | 5 | 1,7 |
| 2 | 2 or 4 | 1,5 |
| 2 | 5 | 1,11 |
| 3 | 1 | 1,5 |
| 3 | 3 | 1,11 |

These sets are subgroups of the units modulo 12. Thus all odd divisors pass exactly when the odd prime factors of m have their residues in the corresponding set. This replaces an exponent-residue test with a restriction on the factorization of the half-index.

If m is even, Thing 2's even-h argument at h=2 gives p≡1 mod5 and p≠±1 mod7; the new unit test h=1 further removes p≡3 mod7. Thus p≡11,51,131 mod280 in this case, and 3∤m. For even h with 3∤h these surviving primes also satisfy the even-h condition, since p^h modulo seven is a nontrivial quadratic residue.

If 3|m, the h=3 test gives (p^3≡1mod7): the other value would divide σ(H) by 7. This forces p≡2 mod5 and, by h=1, p≡2 or 4 mod7. The half-index m must be odd, by the h=2 condition. For any odd h|m divisible by three, the allowed sign occurs only for h≡3 mod4. Consequently (v₃(m)=1) (h=9 impossible) and every prime divisor of m/3 is 1 mod4 (otherwise h=3ℓ fails). Conversely these conditions suffice for the odd-h sign tests in this case. In particular **a≡5 mod24 if 3|m**, and **a≠17 mod18** without any extra condition on rank or height. Core equality and the existence of H remain unproved.

The [integer replay](check-odd-half.py) checks the full residue tables and explicitly controls the Jacobi calculation at arithmetic inputs. The signed Thing 2 paper is the antecedent for p≡3 mod8, the complete-block divisibility and the even-h restriction, not the odd-h refinement.

Team Nonexistence separately checked the 2- and 3-factor removals, canceled reciprocity signs, and independently reproduced the full residue table and the case 3|m.
