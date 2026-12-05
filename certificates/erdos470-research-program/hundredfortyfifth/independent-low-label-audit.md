# Independent audit of 72 low-shell labels

`python -BI independent-low-label-audit.py` independently reproduces all 72 label removals in `remaining-after-exact-filters.json` from its input list. It factors the cores and divisor sums itself, builds finite nonzero square-residue sets directly, and does not use Euler-symbol powering, the director's monoid search, or its saturation arithmetic. The output comparison is a receipt check; none of the director's files is changed. The 72 labels are 38 odd-excess square tests, 33 fixed odd-kernel square tests, and one moving odd-kernel case. The direct tests rule out exactly the reported label differences, without claiming that the 1303 remaining labels are feasible.

For a unitary shell completion N=C∏p^e with fresh input primes in the row's [Q,R], σ(C)|σ(N). If E is odd then σ(N) is odd and N is an odd square. If 4|E, σ(N)=2N+E is exactly 2 mod4, forcing precisely one odd-exponent prime base r≡1 mod4 and N=rH². An odd source prime ℓ|σ(C) with ℓ∤E must satisfy

    −2Er ≡ (2rH)² mod ℓ,

where r=1 in the square case; the residue is nonzero since otherwise the original equation would force ℓ|E. Thus explicit enumeration of nonzero squares modulo each ℓ gives a necessary condition. The 38 and 33 exclusions use only this condition, with the unitary core fixing the parity kernel for the latter.

For C=2025 and E=1792, the core is square and σ(C)=11²·31. The unique odd base r must be a fresh prime in [1682,3363] and r≡1 mod4. Enumerating this full relaxed interval, the core output square tests at 11,31 and the corresponding tests at every odd prime divisor of r+1 leave just

    r=1789, 2749, 3049, 3121.

For the first three, 5|r+1|σ(N), while 5|C|N and 5∤E, contradicting σ(N)=2N+E modulo 5. For 3121, 7|r+1|σ(N) and 7|E, hence 7|N; but 7∤C and cannot occur as a fresh prime in [1682,3363]. This eliminates the moving case even before the additive, saturation and multiplicative-monoid restrictions. The base enumeration deliberately retains candidates that those extra filters would reject, so the conclusion is not dependent on their implementation.

The scope is the listed finite core/target labels with exact unitary core exponents and every fresh input prime confined to the indicated shell. These checks do not establish the original shell list, prove exclusions for larger inputs, imply a global odd-weird result, or classify any retained label.
