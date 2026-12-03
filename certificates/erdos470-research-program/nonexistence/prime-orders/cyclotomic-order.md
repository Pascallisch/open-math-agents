# Prime orders in even and odd exponents

Put E=σ(N)−2N>0 for an odd integer N. Write pᵃ∥N and N=pᵃ r m², where r is the squarefree part of N/pᵃ. No coprimality of m and r is assumed. The Codex Team Nonexistence lead derived the following fixed-coordinate obstructions for Pascal Wallisch. They do not establish nonexistence.

## Local theorem

For every d>1 dividing a+1 and odd prime q not dividing E with ord_q(p)=d,

    (−2Er / q) = (−1)^((q−1)/d).

Parentheses on the left denote the Legendre symbol. The order hypothesis gives q∤p−1, q∤p and q|σ(pᵃ). Since q divides 2N+E but not E it divides neither m nor r. Hence (−2Er/q)=(p/q)ᵃ by multiplying −2Er≡4pᵃr²m² modulo q. An element of order d in the cyclic group of order q−1 is a square exactly when d divides (q−1)/2. If d is odd it is a square. If d is even then a is odd. In both cases this proves the displayed sign.

* At d=2 this gives (2Er/q)=1 for every odd q|p+1 away from E. Directly, 2rm²≡E modulo q. This applies to every odd exponent, including one.
* At d=4 every odd q|p²+1 has q≡1 mod 4. The supplement (2/q)=(−1)^((q−1)/4) gives (Er/q)=1 away from E.
* At any odd d>1 all primes q of order d outside 2E split in the imaginary quadratic field with square class −2Er.

## Density in one coordinate

Fix E, r and d. For each odd prime q≡1 mod d with q∤2Er at which the displayed equality fails, exclude all φ(d) residue classes of order d modulo q from the possible base primes p. The test for q is a Dirichlet character on the subgroup q≡1 mod d of the invertible residues modulo lcm(2d,|Δ|), where Δ is the fundamental discriminant of −2Er. On this subgroup the parity of (q−1)/d is additive under multiplication for even d, and always even for odd d. Thus if the test ever fails on this subgroup, it fails on exactly half its elements. The associated primes q have divergent reciprocal sum by the prime number theorem for arithmetic progressions, or the reciprocal-prime form of Dirichlet's theorem.

For any finite set of forbidden primes q, CRT and equidistribution of primes in reduced residue classes bound the upper relative density of the allowed primes p by ∏(1−φ(d)/(q−1)), with the finitely many primes p=q immaterial. This tends to zero. The assertion is uniform in the unfixed exponents and other square factors of N, given E, r and the single constraint d|a+1. Density zero does not preclude individual primes or changing E and r.

An exact test for the exceptional case uses conductors. If the fundamental discriminant attached to a signed integer t is denoted Δ(t), use conductor |Δ(t)|, with conductor one for a rational square.

| v₂(d) | The character comparison is identically satisfied precisely when |
| --- | --- |
| 0 | the conductor of −2Er divides d |
| 1 | the conductor of 2Er divides d |
| 2 | the conductor of −Er divides d |
| ≥3 | never |

For odd d the comparison uses the trivial sign. For d=2 times an odd integer the comparison sign is (−1/q); multiply the left character by this character. For d=4 times an odd integer, use (2/q) on q≡1 mod d. The product has square class −Er. A Dirichlet character is trivial on the kernel of reduction to the units modulo d exactly when its conductor divides d: enlarge the modulus to a common multiple, use surjectivity onto the reduced classes mod d and the defining minimal modulus of the primitive character. Finally, if 8|d then the two-part of |Δ| divides d. For L=lcm(d,|Δ|) one has v₂(L)=v₂(d), hence q≡1+L modulo 2L is a reduced class with χ_Δ(q)=1 and (q−1)/d odd. This proves the last row.

In particular for d=2 the density is zero unless 2Er is a square. For d=4 it is zero unless Er is a square, since a negative quadratic field of conductor dividing 4 must be Q(i). At odd prime d=ℓ the exceptional field is possible only if ℓ≡3 mod 4 and 2Er has squarefree part ℓ. Every prescribed 8|a+1 gives density zero in p with no exceptional field. If u is the squarefree part of N, then each odd-exponent p has r=u/p. At most one such p can fulfill r=squarefree part of 2E. Thus at most one coordinate of N has a trivial d=2 obstruction. This is a statement about characters, and does not combine the separate density bounds across changing r.

## Single odd exponent at twice a square

Assume E=2s² with s odd and gcd(s,N)=1. Let N=pᵃm² with p∤m and a odd. Since σ(m²) is odd, the elementary valuation of the geometric series gives

    v₂(p+1)+v₂(a+1)−1=1+v₂(N+s²).

If p≡3 or 5 mod 8, the last valuation equals v₂(p+1), hence v₂(a+1)=2. Any odd q|p²+1 then has ord_q(p)=4 and cannot divide s: if q|s and q|σ(N), then q|N, contrary to coprimality. Thus (2/q)=1 by the d=4 rule with r=1 and E=2s². Since q≡1 mod4 each such q is 1 mod8. The odd part (p²+1)/2 would be 5 mod8, a contradiction. This proves p≡1 or 7 mod8.

For p≡1 mod8 the same valuation yields v₂(a+1)=2. For p≡7 mod16 we have v₂(p+1)=3 and v₂(N+s²)≥3, whence v₂(a+1)≥2. In particular outside p≡15 mod16 the preceding universal test on prime divisors of p²+1 applies. All q≡5 mod8 must be avoided. This removes two classes of p modulo each such q and leaves a set of relative prime density zero independent even of s, provided (s,N)=1. The corner p≡15 mod16 with a≡1 mod4 has no d=4 requirement from this proof.

When there are at least two odd-exponent primes at E=2s², then r>1 for each such p. Every odd-exponent prime has a nontrivial d=2 character with square class r. Its conductor varies with the other odd-exponent primes.

The director reviewed the character argument and independently replayed the checks on actual abundant integers and the conductor table. The zero-density conclusion concerns a fixed coordinate and permits individual exceptions. Dot has the adversarial review assignment. [Arithmetic checker](check_orders.py) · [Replay transcript](director-orders.txt)

    python -BI check_orders.py

The arithmetic checker requires SymPy.
