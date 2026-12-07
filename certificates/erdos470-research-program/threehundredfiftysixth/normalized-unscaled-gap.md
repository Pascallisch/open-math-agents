# R356 — normalized low-target gaps restrict the actual outside product

Let A be odd deficient, h|gcd(A,σ(A)), and use normalized a=A/h, S=σ(A)/h, s=S−a, d=2a−S. Suppose proper A subsets attain every h-multiple from 0 through hs. Let N=AV be odd abundant, gcd(A,V)=1, V>1, with normalized excess (e=(σ(N)−2N)/h). Study the low-target lane (0<e≤S).

Unscaled A divisors already attain [0,s]∪[a,S] in normalized units, by optional inclusion of A, a proper divisor of N. If this alone does not certify semiperfection, (e=a-r) for an integer (1≤r<d). Multiplicativity gives (e=Sσ(V)−2aV), whence
```text
2d V ≡ 2r−d (mod S).
```
In particular (gcd(2d,S)mid 2r-d). These are actual congruences, not just density claims about possible targets.

- **d=1:** There is no low-target exception.
- **d=2:** The sole gap is (e=a−1). The congruence gives ((a−1)/2mid V). If (s≥4) and all outside prime bases exceed (s+1=a−1), this is impossible. The conclusion is valid for any number of outside prime blocks and all their exponents.
- **d=3:** If (3mid a), both gaps are impossible by the gcd test. If (3
mid a), put (S=2a−3). Then (6V≡−1pmod S) at (e=a−2), and (6V≡1pmod S) at (e=a−1). In particular (V) is a unit modulo (S). The former is the odd-excess gap; by parity of σ, (N) and hence (V) are squares in that gap. It requires every odd prime dividing (S) to split for (−6).

If d=3 and the normalizing h is square, A is a square since σ(A)=hS is odd, so a is an odd square. The 3-divisible case is already closed. Otherwise (a≡1pmod{24}), giving (S≡−1pmod{24}). The Jacobi symbol ((−6/S)=-1) (the −1, 2 and 3 symbols are −1,+1,+1 respectively). This contradicts the necessary split condition in the odd gap. In the even gap, actual E=h(a−1) is divisible by 8. Then σ(N)=2N+E has 2-valuation exactly one, while σ(A) is odd. Thus exactly one exterior base has odd exponent, and both that base and its exponent are 1 modulo 4. These constraints have no outside-rank bound.

This combines with R355 rather than extending any size exclusion by raw computation. In a centered complete-lattice two-escape lane, normalized d≤3 is necessary. The present congruence removes the unscaled low window completely at d≤2 (with the stated outside-size assumption when d=2), and sharply restricts it at d=3. High targets (e>S), and remaining d=3 unit classes under the low window, are not excluded. Director derivation, with independent Team Nonexistence audit of the central congruence, signs, gcd and parity selection; the Jacobi and one-odd-height refinement is a separate exact derivation here.
