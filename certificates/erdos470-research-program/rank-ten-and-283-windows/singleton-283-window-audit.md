# Independent audit of the 283 intermediate-window sieve

The interval inequality in the director's window calculation is valid for the 3,5-free singleton-283 branch. Its use gives a conditional lower bound on the number of squared prime bases beyond the final endpoint; it does not close the infinite tail. The finite input bound must include σ(283)/283 and be an upper bound for all retained square factors through 10⁷. The director reports the independent double implementation <1.245937; this audit did not independently regenerate that finite receipt.

Let W=3396, A=280, X<Y, and 1≤R<X. In each of the 280 admissible classes a mod W, apply Montgomery–Vaughan, *The large sieve*, Corollary 1, (1.7)–(1.8), to n with X<Wn+a≤t, for X<t≤Y. For p∤W the unused classes have ν(p)=3 for inert output primes and ν(p)=1 otherwise, with the former consisting of 0 and the two distinct cubic roots. For p|W use ν(p)=0. The primality exclusion is valid because q>X>R; q cannot equal a sieving prime. The large-sieve corollary has a refined denominator involving N+qR, which is bounded above by N+R², so it yields

    C(t) ≤ A/G(R)·[(t−X)/W+1+R²].

The additional 1 is a safe interval-length bound; the nonintegrality of endpoints only decreases the count. A direct partial summation from X to Y cancels the endpoint terms arising from (t−X), yielding

    sum_{X<q≤Y} 1/q
      ≤ A/G(R)·[log(Y/X)/W+(1+R²)/X].

Intervals (X,2X] partition the relevant primes without duplication. If Y is a prime, it belongs to the previous interval and is excluded from the strict tail q>Y. [Montgomery–Vaughan primary paper](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf#page=2)

## Denominator controls

[Independent Python replay](singleton-283-window-audit.py) builds smallest prime factors, constructs each squarefree summand as an exact numerator and denominator, floors each whole summand to 10⁻¹⁵, and sums. This differs from the director's recursive per-factor rounding in [denominators.cpp](../eightyninth/denominators.cpp). The results below are integer lower bounds scaled by 10¹⁵, and all exceed or equal the corresponding recorded table values, as expected.

| R | Independent lower bound | Director's table lower bound |
|---:|---:|---:|
| 13 | 2183333333333333 | 2183333333333333 |
| 512 | 4185040198641164 | 4185040198641158 |
| 12000 | 6486614420882742 | 6486614420882640 |
| 331000 | 9221999107475661 | 9221999107472881 |

The check samples four radii; it is not a replay of every denominator in the table. The C++ recurrence takes a floor after multiplying each factor, and therefore stays below the exact nonnegative summand. The reciprocity condition in that implementation correctly identifies (283/p)=−1.

## Arithmetic and scope check

The rational logarithm series in [window.py](../eightyninth/window.py) bounds log 2 above and log(2/1.245937) below, while rounding every window contribution upward. The nonrigorous floating calculation selects only a legal radius; every subsequent calculation uses integer or rational arithmetic. For the 38th endpoint Y=2,748,779,069,440,000,000, the saved cumulative upper bound is 0.467034573506991, below log(2/1.245937)=0.4732593232707275... . After also reserving 1/(2·10⁷) for the quadratic correction in log(1+1/q+1/q²), the remaining positive log-index requirement implies at least 17,110,324,424,107,011 distinct squared bases q>Y, as recorded in [windows.json](../eightyninth/windows.json). This count depends on the reported finite input bound and on every intervening denominator table entry being correct; the four checks above are spot checks, not a complete independent certificate.
