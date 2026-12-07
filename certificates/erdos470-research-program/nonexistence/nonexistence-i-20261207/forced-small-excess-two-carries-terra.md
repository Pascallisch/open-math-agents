# The forced prefix below three marked primes

Nonexistence I, 7 December 2026. This is a sharp small-excess specialization of the director's `actual-excess-directive/angular/order/carry-width-at-actual-excess.md`, using Thing 2's T25 carry description. The underlying below-3p low-band identity is already recorded in `hundredfortysecond/duet20-review.md` and `nonexistence/arbitrary-tail-lowband-audit.md`; the two-anchor analogue and an actual control are in `first-abundance/two-anchor-low-target.md`. The carry-prefix formulation below does not claim a new general low-band theorem.

Let N=Mp^a be odd strictly primitive abundant, with p odd, p∤M, M>1, and true E=σ(N)−2N satisfying 0<E<3p. Let A=σ(M) and Y(M) be the subset sums of distinct divisors of M. Then

    N is semiperfect  iff  E∈Y(M) or E−p∈Y(M),                  (1)

where the second alternative is omitted if E<p. To see this, no p²-divisible divisor can occur in an excess representation since p²≥3p>E. The total coefficient in the p-row is a subset sum of odd M-divisors at most E/p<3. The only possibilities are 0 and 1: there is exactly one divisor 1 and no divisor 2. Thus the first row sums to E or E−p, and conversely either literal cofactor sum, optionally together with the proper divisor p, represents E. No completeness of Y(M) is assumed. The statement covers all a≥1 at the same actual E.

In the director's carry notation E≡A mod p. At level 1 the only physically feasible accepting-path carries are

    (A−E)/p       if E∈Y(M),
    (A−E)/p+1     if E≥p and E−p∈Y(M).                         (2)

For a≥2, p²>E and every selected digit in rows 2 and above must be zero, so all carries from level 2 onward form the unique forced suffix. Thus in this range Thing 2's entry question reduces sharply to the two actual cofactor queries in (1), irrespective of τ(M) or the length of that suffix.

Some direct consequences, still for actual E, are:

* If E=p+1, N is semiperfect by 1+p. More generally E−p dividing M suffices whenever p≤E<3p.
* If N is weird and p≤E<3p, both E and E−p are holes in Y(M). Strict deficiency of N/p gives E=A−p[2N/p−σ(N/p)]<A. By complement symmetry A−E and A−E+p are holes too; when A>2E these four are distinct.
* At E=2 every odd p satisfies E<p, but 2∉Y(M) because M is odd and has only one divisor 1. Hence the unique forced prefix cannot be entered. This is the exact small-target obstruction, not a proof that an abundant E=2 input exists.

The condition E=p+1 is an infinite conditional parameter family; no assertion is made that infinitely many primitive abundant instances with that exact true excess are known.

## Actual and even controls

For 32445=3²·5·7·103, the actual E is 6 and the four deletion deficiencies are 1662,2162,1158,6. At p=5,a=1, M=6489, A=10816 and d=2162. Since 6∉Y(M) but 1∈Y(M), only the second candidate in (2) survives: carry 2163=d+1. It certifies the unique representation 6=1+5. At p=3,a=2, M=3605 and A=4992; 6∈Y(M), 3∉Y(M), so only the first candidate survives, and the forced path is 0→1662→2218. This agrees with the interval certificate in `t25-interval-reachability-terra.md`.

For comparison, 70=2·35 is even, so the odd-p proof does not apply in general. Here a=1, however, and direct computation still gives Y(35)∩{4,2}=∅; this matches its absent carry into d+Y⁻ and its actual weird excess E=4. It is a control, not an odd example.
