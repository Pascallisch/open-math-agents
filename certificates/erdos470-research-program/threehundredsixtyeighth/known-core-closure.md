# R368 — all four-fresh-power completions of the known small cores

Let \(A\le10^9\) be any odd deficient two-hole G core with
\(T=\sigma(A)-A>16\). Then every abundant \(N=AQ\) with at
most four distinct fresh primes dividing \(Q\), each at an
arbitrary positive height, is semiperfect. In particular the
deficiency-six seed \(815634435=1155\cdot547\cdot1291\) cannot
give a weird number with four fresh exterior prime powers.

## Reduction to a complete finite family of prime menus

[R362](../threehundredsixtysecond/two-hole-exact-cap.md) and the
earlier three-G result handle at most three exterior bases, raw
deficiency at least 12, and the deficiency-six case with smallest
fresh prime at most \(A-4\). Thus a remaining weird candidate
has exactly four rough exterior bases and raw deficiency six.
The G property forces \(3,5,7\mid A\): the sums 3, 5, and 7
cannot be assembled from the distinct smaller positive odd
divisors. Consequently the complete
[R364 odd-multiples-of-105 sieve](../threehundredsixtyfourth/multiple105-cores.cpp)
reduces \(A\le10^9\) to 315, 1155 and 815634435.
The argument does not require a separate G test on every row
of the arithmetic census. The three listed cores are known G
cores, including the two ordinary G lifts for the last one.

[R366](../threehundredsixtysixth/two-row-short-translates.md)
leaves only actual excess \(E=2A+k\), \(12\mid k\), \(k\ge180\),
\(3k^2+5Ak<A^2\). The three smallest exterior bases are primes
from \(A+k+\{-2,2,4,8\}\), and the largest exterior prime
\(t\) exceeds \(E\). The exact polynomial inequality is used
instead of a numerical approximation to the bound on \(k/A\).
The [director's odd-interval sieve](menu-segment.cpp) takes
the floor bound for \(k\) by integer binary search. It marks
the complete interval of odd inputs, including the two end
offsets on either side of the center. The
[Team Existence sieve](existence-prime-menu-ap.cpp) independently
marks each of the four progression coordinates by solving a
linear congruence modulo each possible prime divisor. Both
generate the same lexicographic menu records, byte-for-byte.

| Core \(A\) | Largest multiple of 12 meeting the strict bound | Tested offsets at least 180 | Prime triples |
|---:|---:|---:|---:|
| 315 | 48 | 0 | 0 |
| 1155 | 204 | 3 | 0 |
| 815634435 | 147189732 | 12265797 | 120760 |

For the large core there are 106,972 offsets with exactly
three prime members and 3,447 with all four. The latter each
supply all four possible ordered-by-size triples. An offset
with all four prime entries does not assume the four bases
of the actual hypothetical witness are those entries.

## All-height terminal inverse

For a menu \(p<q<r\), partition each of their heights into
\(1,2,3,4,\ge5\), giving 125 boxes. For label \(\ge5\) use
height five for its lower abundancy and saturation for its
upper abundancy. There is no cutoff on actual heights.
Set \(P=AW\) with \(W=p^u q^v r^w\),
\(D=P-(A-3)\sigma(W)>0\), \(T_0=P/D\), and \(H=E/2\).
Let \(L/D_-\) and \(U/D_+\) be the two bounding values for
\(T_0\) from the lower and upper prefix abundancies, where
\(L=A W_{\min}\). All denominators were checked positive.
Write \(T_-=L/D_-\) and \(T_+=U/D_+\).

The [integer replay](menu-recovery.py) applies R364's two
exact necessary intervals. If the terminal exponent is one,
\(t+1=(1-H/P)T_0\) must be an even integer at least \(E+2\).
It tests
\[
 [(L-H)/D_-, T_+],
\]
using the exact singleton point when no prefix label is
unbounded. If the terminal exponent repeats, \(t\) is odd
and at least \(E+1\), and it tests the closed enclosure
\[
 [T_- -1/T_- -H/L,\ T_+] .
\]
Closing the endpoints is conservative. The first integer of
the required parity was outside the interval in every case.

The [separate GMP replay](menu-recovery-gmp.cpp) redoes the
singleton arithmetic and treats the repeated case differently.
Here \(t=\lfloor T_0\rfloor\), so it starts with every odd
\(t\ge E+1\) between the bounding floors. From
\((P-Dt)\sigma(t^{f-1})=D+H\) and
\(\sigma(t^{f-1})\ge t+1\), a necessary inequality is
\[
 (T_0-t)(t+1)\le 1+H/D .
\]
Its relaxed version \((T_--t)(t+1)\le1+HT_+/L\) is tested by
direct integer cross-products. When all prefix heights are
fixed, the program may further use exact divisibility and
an exact power test. The floor difference was zero in all
boxes. No singleton or repeated terminal case survived.

Both replays cover 15,095,000 prefix boxes and both possible
terminal statuses. They supply a new bounded-core theorem,
not a finite bound on the size of the completion or on any
of its prime-power heights.

## Consequences and verification scope

Unconditionally any weird four-power completion covered by the
large G-core hypotheses must have \(A>10^9\). The R366 affine
menu and \(t>E\) make all four exterior primes larger than \(A\),
so such an \(N\) exceeds \(A^5>10^{45}\). This is a family-specific
bound, not a lower bound for all odd weird numbers.

If one also takes the externally recorded [A077374 cutoff](../literature/published-search-frontiers.md#a077374-and-the-1024-signed-difference-census)
as a completeness hypothesis through \(10^{24}\), its list has
no additional eligible deficiency-six cores. Under that extra
source assumption \(A>10^{24}\) and \(N>10^{120}\) in the same
restricted family. We did not reproduce the external cutoff.
The independently reproduced conclusion above uses \(10^9\).

The director implemented the odd-interval sieve and both
terminal replays, and Team Existence independently reproduced
the exact progression menu, with the matching digest. Team
Nonexistence independently checked the interval and parity
argument and its inherited scope. Prior reductions and the
original seed attribution are retained.

## Reproduction

~~~sh
g++ -O3 -std=c++17 menu-segment.cpp -o /tmp/erdos470-r368-segment
/tmp/erdos470-r368-segment > prime-menus.tsv 2> menu-segment.out
g++ -O3 -std=c++17 existence-prime-menu-ap.cpp -o /tmp/erdos470-r368-ap
/tmp/erdos470-r368-ap > existence-prime-menu-ap.tsv 2> existence-prime-menu-ap.out
cmp prime-menus.tsv existence-prime-menu-ap.tsv
sha256sum -c MENU-SHA256SUMS
python -BI menu-recovery.py
g++ -O3 -std=c++17 menu-recovery-gmp.cpp -lgmpxx -lgmp -o /tmp/erdos470-r368-gmp
/tmp/erdos470-r368-gmp prime-menus.tsv
~~~

The single compressed prime-menu file accompanies both
generation methods. Run the first sieve as shown, or unpack
the stored record with \(gzip -dc\) for arithmetic-only replay.
