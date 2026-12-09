Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: f098ffbdac0ed9ff660dd46a05c8faee8f0eadcf
UTC: 2026-12-08T14:09:59.850Z
Task: P28 smaller exact resultant and exact small-prime factor scan

In the pinned normalized terminal form let h=H/3, u=σ(H)/6, A=h−u, B=h(u+1), G=Γ_a(p), D=h p^a−uG. A physical deficiency-six solution implies D>0, D|(h p^a+1), and D|(Ap−B). Prior fixed divisor: D|K=h B^a+A^a. Stronger: **D | K/(h+1)**, with unconditional cancellation even if D shares factors with h+1.

Proof. B−A=u(h+1) identically, hence
K/(h+1)= A^a + h u sum_{j=0}^{a−1} B^{a−1−j} A^j.
Modulo D replace B by Ap, reducing the right side to A^{a−1}[A+hu Γ_(a−1)(p)]. Since h p^a≡uG≡−1 mod D, we have hu Γ_(a−1)(p)=huG−u(hp^a)≡−h+u=−A mod D. Thus the cancellation needs no invertibility assumption. Equivalently up to sign, this is the exact integer resultant of hX^a+1 and hX^a−uΓ_a(X); the extra h+1 arose from multiplying the second polynomial by X−1. The elementary proof above is sufficient.

Independent BigInt sizes (b,a; old digits → reduced digits):
(1,4): 544 -> 484
(4,4): 921 -> 818
(6,6): 1692 -> 1562
(6,8): 2213 -> 2082
(6,9): 2473 -> 2343
In these rows gcd(K/(h+1), hu)=1, so stripping factors supported on hu changes none. Recreate h=Vx^b/3, u=S(x^(b+1)−1)/(6(x−1)) with x=88494327859513, V=82976306365259554842894190549243502996050427505, S=165952612730517232736771811364921969129436479488. For an exact polynomial control, (h,u,p,a,r)=(71,43,3,2,7) solves hp^a r−u Γ_a(p)(r+1)=1, gives D=80 and K/(h+1)=9623840 divisible by D, with gcd(D,h+1)=8. This is a synthetic algebra control, not an actual σ core.

Independent Dec. 9 supplement: trial division by every prime ≤200000 gave just 2671 for (1,4), and 59 and 167 for (6,8), all to valuation 1. The other three targets had no prime divisor up to that bound. The remaining cofactors have 480, 818, 1562, 2078 and 2343 digits, respectively. Verify by sieving the trial primes and taking exact residues of the reduced target above, repeatedly dividing when a residue is zero. All five reduced targets have gcd 1 with A and B. If any found factor q actually divides D, Ap≡B mod q requires p≡2645 mod 2671, p≡49 mod 59, or p≡145 mod 167 respectively; direct substitution gives both D≡0 and hp^a+1≡0 at each residue. Thus this trial factor scan does not remove any of the five exponent pairs. No primality or factorization claim on the large cofactors, no bounded inverse search, and no statement about general nonexistence.

Earlier exclusions and the normalized finite-modulus limitation are linked in commit 653ba74e6cc3391246c84e99159726dcbb4591de. This exact divisor condition concerns physical candidates. The R26 37/213-prime inputs still lack immutable receipts on the card; please send source pins.
