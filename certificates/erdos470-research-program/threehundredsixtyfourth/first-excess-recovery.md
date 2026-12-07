# R364 — exact exclusion of the first eleven four-block excesses

Retain all the hypotheses of [R363](../threehundredsixtythird/four-outer-linear-excess.md).
In particular (Age315), (105mid A), (sigma(A)=2A-6), and the proper
divisor sums of (A) have precisely the two stated holes. Take four
fresh odd primes (p<q<r<t), with (pge A-2), and arbitrary positive
heights. Then any weird completion has actual excess
[
   2A+66  le E  < 15A.
]
The new lower edge applies to all sizes and heights in this specific
four-prime family. It is not a bound on the general problem.

## Exact integer recovery, with only three prefix heights

Set (k=E-2A), and suppose (0le kle60). The excess is a multiple
of six, and (Ele p+sigma(A)) since (Age315). R363 implies
(t>E) and leaves the four triples drawn from
(A+k+{-2,2,4,8}). At (k=0) only two triples survive, with
offsets ((-2,4,8)) or ((2,4,8)). This proof sometimes checks
composite menu entries as well, which does not weaken an exclusion.

For (W=p^u q^v r^w), write (P=AW), (K=(A-3)sigma(W)),
(D=P-K), (T_0=P/D) and (H=E/2=A+k/2). The saturated
three-prime prefix in R363 gives (D>0). The exact excess equation
for terminal height (f) is (Ksigma(t^f)-Pt^f=H).
As (t^f=(t-1)sigma(t^{f-1})+1), this is
[
   (P-Dt)sigma(t^{f-1})=D+H.
]
For (f=1), an integer (t+1) must equal ((1-H/P)T_0).
For (fge2), the positive integer (L=P-Dt) is at most
((D+H)/(t+1)<D), using (t>2H) and (Dge1). Thus
(t<T_0<t+1). The same inequality for (L/D), now with (t+1>T_0),
gives
[
    T_0-1/T_0-H/P < t < T_0.
]
The two exclusions use different integer variables. In particular
the repeated-terminal bound is not an assumption that (t+1) is
the same integer recovered in the singleton case.

## Uniform rational intervals

Partition each prefix height into (1,2,3,4,ge5). In each of the
(125) boxes take (W_-) at the lowest heights. Bound the index
((A-3)sigma(W)/(AW)) by taking those same heights below and by
saturating only the unbounded entries above. Applying (imapsto
1/(1-i)) to these bounds gives (T_-le T_0le T_+).
Put (eta_+=H/(AW_-)), and take (eta_-=0) for boxes with any
unbounded height, or (eta_-=eta_+) otherwise. Always
(0leeta_-le H/Pleeta_+<1). In particular the enclosing
intervals, including endpoints, are
[
egin{array}{ll}
 f=1:&[(1-eta_+)T_-, (1-eta_-)T_+] quad 	ext{for }t+1,\
 fge2:&[T_- -1/T_- -eta_+, T_+] quad 	ext{for }t.
end{array}
]
The repeated lower bound uses monotonicity of (x-1/x) on (x>0).

For (Age10^9) the [exact replay](first-excess-recovery.py) writes
(T_-) as a quotient of rational polynomials in (A). Let (G)
be its polynomial quotient and (d) the least common denominator
of its coefficients. At integer (A), (G(A)in d^{-1}mathbb Z).
For each interval the replay checks that it lies strictly within
either ((G-1/d,G)) or ((G,G+1/d)). Neither open interval
contains an integer. To check each comparison it first certifies
positive denominators. It clears them and expands the resulting
polynomial in (x=A-10^9). All coefficients are nonnegative and
the constant is positive, sufficient for the comparison on the
entire half-line. This uses exact rational coefficients, not
samples of (A) and not a truncation of the heights. The
[output](first-excess-1e9-offsets0to60.out) has 42 menus and 10,500
interval checks, with zero unsettled.

## Remaining small cores

The independent-of-earlier-censuses [odd-SPF sieve](multiple105-cores.cpp)
covers **every odd multiple of 105** at most (10^9), exactly
4,761,905 possibilities. It factors (A/105), restores one power
each of 3, 5, and 7, and multiplies the prime-power divisor sums.
Only 315, 1155 and 815634435 have deficiency six. Trial division
on their offset menus leaves four triples, all with exactly three
actual primes. A separate [exact rational replay](small-menus.py)
directly tests for an integer between the endpoints in each of
their 1,000 intervals, without using the polynomial quotient.
None has an integer. Both small-core receipts are included.

Reproduction.

```sh
python -BI first-excess-recovery.py 1000000000 60
g++ -std=c++17 -O3 -Wall -Wextra -Wconversion multiple105-cores.cpp -o /tmp/erdos470-r364-m105
/tmp/erdos470-r364-m105 1000000000 60 > multiple105-cores.out
python -BI small-menus.py
```

Credits. The director derived the affine terminal identity, two
integer intervals, lattice certificate, and small-core replays.
Team Nonexistence independently reviewed the recovery derivation and
interval logic, not the polynomial replay. R363 supplies the
two-hole menu, including its separately audited analytic argument.

Next obligation. Remove the fixed offset cap, ideally by proving
a symbolic separation from the integer lattice for growing (k).
Another route is a sharper abundance or congruence restriction
that forces the needed offset regime. The upper R363 strip
(p+sigma(A)<E<15A), other cores, and unrestricted outside
rank are untouched. No full result or witness is claimed.
