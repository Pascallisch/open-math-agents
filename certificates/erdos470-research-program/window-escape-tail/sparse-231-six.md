# A sparse-tail excess-six target at C=231

The odd deficient squarefree seed C=231=3·7·11 has σ(C)=384, deficiency 78, and gcd(2C,σ(C))=6. Its divisor subset sums omit 6: only 1 and 3 are available below 6. Thus the unavoidable excess divisibility does not eliminate this initial hole.

For any odd t with gcd(t,1155)=1, multiplicativity gives

  σ(Ct)−2Ct = 6[64σ(t)−77t].

Accordingly, an exact solution of

  64σ(t)−77t=1                                           (1)

would yield an odd weird N=Ct of excess 6: no divisor 5 occurs, so the only divisors of N at most 6 are 1 and 3. The cofactor t may have arbitrarily many prime factors and arbitrary exponents. This is an exact construction target, not a claim that such t exists.

Every solution of (1) has gcd(t,σ(t))=1 and

  t≡59 (mod 64),

because 77≡13 and 13⁻¹≡5 mod64. Also gcd(N,σ(N))=3: it divides the excess 6, N is odd, and 3 divides both N and σ(C). These are necessary, not sufficient, conditions.

## A singleton-kernel parameterization

A concrete unrestricted-rank subfamily takes t=r x² with r a fresh odd prime, gcd(r,x)=1 and gcd(rx,1155)=1. Put A=x² and T=σ(x²). Solving (1) for the singleton gives the **unique** candidate

  r=(64T−1)/(77A−64T),    77A−64T>0.                  (2)

It must be an integer prime coprime to 1155x. Equivalently the positive denominator divides 77A−1 and r+1=(77A−1)/(77A−64T). The congruence t≡59 mod64 forces r≡3 mod8, since x is odd. Equation (2) leaves the rank and exponents of x unrestricted.

There is an unbounded obstruction to the tempting one-base version: x cannot be a prime power. Every base of x is at least 13, so T/A<13/12. The denominator in (2) is positive, and the right side is strictly below

  [64·(13/12)]/[77−64·(13/12)] = 208/23 < 10.

But a fresh odd r coprime to 1155 is at least 13. The case x=1 also fails directly, giving r=63/13. Thus a successful singleton-kernel cofactor needs at least two distinct prime bases in x, with no bound on their exponents. This does not exclude the full lane or the lane with a different squarefree kernel.

## Actual deficient control

For x=13, A=169 and T=183, so (2) gives r=11711/1301=9+2/1301; it is neither integral nor a permitted fresh prime. Taking the actual fresh prime r=67 instead gives

  t=11323,  σ(t)=12444,  t≡59 mod64,  gcd(t,σ(t))=1,
  N=2615613,  σ(N)=4778496,  E(N)=−452730.

Thus even the required cofactor residue and gcd occur in an actual 5-free extension, while the exact equation fails and the extension is deficient. This is a near miss, not a witness.

Run `python3 sparse_231_six_control.py` for standard-library exact checks of the seed hole, index comparison, formal inversion and actual control. The work does not assert a completion, a lower density, or a global exclusion.
