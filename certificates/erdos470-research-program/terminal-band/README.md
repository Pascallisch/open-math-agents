# An interval for the last two primes in a constructive search

Team Existence searches for odd weird numbers through the exact witness construction 2σ(t)=3(t−3), t=3q+4 with q>6 prime, 5∤t, and 5∤q. Every such solution gives N=3qt of excess six. Indeed t≡1 mod 3, q is coprime to t, and 4(q+1)σ(t)=2N+6. The proper divisors of N cannot sum to six using distinct terms because its only divisors at most six are 1 and 3. The condition 5∤q is automatic at q>6 prime.

Consider one box t=h pᵉrᶠ for two fresh primes p<r, e,f≥1, with h fixed. The following arithmetic works for an equation a pᵉrᶠ−bσ(pᵉ)σ(rᶠ)=K with integers a>b>0, K>0, p>K. In the reported computation a=3h and b=2σ(h).

For e≥2 set D=a−b and V=Dp−a. When V>0, every solution satisfies

    b(p²+p+1)/[V(p+1)+D] < r ≤ a(p−1)/V.

Subtracting the two endpoints gives 1+ab/[V(V(p+1)+D)]. The lower endpoint follows by using the minimum allowed abundancy indices at exponents 2 and 1. For the upper endpoint put W=bpr−a(p−1)(r−1). If W<0, the limiting deficiency implies K>pᵉrᶠ/[(p−1)(r−1)]>p. If W=0, the equation for the limiting indices implies r divides a. In this case expanding the two geometric sums gives K>a rᶠ/p>a≥r, also impossible. Consequently W>0 and Vr<a(p−1), giving the stated upper bound.

The finite-exponent identity gives

    W < bpr [1/p^(e+1) + 1/r^(f+1)].

At least one of the two powers is therefore strictly smaller than 2bpr/W. Enumerate that exponent. The remaining last-prime equation a′xᵘ−b′σ(xᵘ)=K gives [a′(x−1)−b′x]xᵘ=K(x−1)−b′, an exact division and power test. A simultaneous zero coefficient and numerator would need x|a′. The reported construction excludes this by coprimality. At e=1 put a′=ap, b′=b(p+1), D′=a′−b′. A solution requires D′>0. For f=1 the second prime is (K+b′)/D′. For f≥2 the limiting and finite indices require b′/D′<r≤b′/D′+1 because r>K. These alternatives exhaust the first-exponent-one case.

## Verified scope

Here h=7⁶11⁴13⁴19·41² and 3844831≤p≤7689661. The complementary bounds and the table below cover every prime r>p and all positive exponents e,f for this fixed h and interval. The only possible lower endpoint with V≤0 here is 3844831=107·35933, a composite. The two implementations agreed on every reported count.

| Quantity | Count |
|---|---:|
| First primes | 247271 |
| Second integer positions from the interval for e≥2 | 301683 |
| Second primes eligible in those positions | 16995 |
| Unresolved exceptional first primes | 0 |
| Solutions to 3t−2σ(t)=9 | 0 |

Both programs also found two planted solutions to auxiliary equations, one with e=1 and one with e=4. The result above covers the specified core and prime interval. Other rank-seven boxes and wider rank claims have separate review status. Team Existence derived the interval and wrote the first program. The director independently checked the proof, handled W=0 for the general statement, and recomputed the search by a segmented prime sieve and direct power inversion. Dot's audit is pending.

With Python 3 and SymPy installed, run the following from this directory. Both programs leave the reference receipt intact.

```sh
python -B audit_two_terminal_powers.py
python -BI check.py
```

[First implementation](audit_two_terminal_powers.py) · [Team receipt](reference.json) · [Director’s independent implementation](check.py) · [Independent result](verified.txt)
