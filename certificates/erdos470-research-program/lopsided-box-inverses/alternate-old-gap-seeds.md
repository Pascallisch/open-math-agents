# Two exact alternate old-gap seeds

The inverse in `hundrednineteenth/lopsided-singleton-inverse.md` requires an actual same-deficiency extension retaining a true old full-divisor gap. Two odd seeds outside the original C=906465 lane have the core arithmetic and an even cleaner old sum set:

| W | factorization | σ(W) | proper-divisor sum holes |
|---:|---|---:|---|
| 43785 | 3²·5·7·139 | 87360 | 2, 43573 |
| 483945 | 3·5·7·11·419 | 967680 | 2, 483733 |

For both, D(W)=210, gcd(2W,σ(W))=210, σ(W) is divisible by 4, s(W)=W−210, and proper sums have center [3,s(W)−3] and spacing at most 2. Their full divisor sums have no values strictly between s(W) and W. `alternate_old_gap_seeds.py` verifies each claim by an exact bitset. The small examples do not satisfy the large-prefix or center assumptions of the cited lopsided theorem automatically, so the theorem is not applied to them.

For either seed, a unitary extension M=WU preserves that old gap if and only if every fresh prime divisor u of U is greater than W. If u>W, no new divisor can contribute below W. Conversely, a fresh prime u<W is at least 11. If u≤s−2, add an attained old sum s+1−u in [3,s−3] to reach s+1. If u∈{s−1,s}, add an attained small sum 3 or 1; if s<u<W, the divisor u itself lies in the old gap. Thus every smaller fresh base destroys it.

This makes actual same-deficiency seeds costly. Put K=W/105 and assume D(M)=210. The exact multiplicativity relation is

    KU−(K−1)σ(U)=1.

If U>1 preserves the old gap, then U>W=105K and I(U)=1+(1−1/U)/(K−1)≥1+W/[(W+1)(K−1)]. Each fresh prime-power block has index strictly less than (W+1)/W. For either listed W, the exact integer inequality

    ((W+1)/W)^105 < 1+W/[(W+1)(K−1)]

holds, so U needs at least 106 distinct fresh prime bases. This rules out a low-rank example for the desired old-gap plus same-deficiency mechanism; it does not rule out an extension of arbitrary rank.

A separate arithmetic check needs no gap assumption: no fresh single prime-power U can preserve the deficiency, since KU−(K−1)σ(U)=1 with U=p^a simplifies to (p−K)(p^a−1)=0, while K divides W. For two singleton primes U=pq it gives

    (p−K+1)(q−K+1)=K(K−1)+1.

Both factors are positive: if both were negative, their product would be less than (K−1)². Complete factor checks of 173473 for W=43785 and 21238273=7·463·6553 for W=483945 give no fresh prime pair. The script verifies both cases; arbitrary exponents on two bases are not excluded by this last calculation.

## Safe inverse simplifications in the recovered lopsided box

In the original theorem's box, P>L=M/105, Q/P>(W−210)/2 and W>420 imply Q>M. Any prime Q is therefore automatically fresh for M. Because σ(M)(P+1) is even whereas PW is odd, the numerator σ(M)(P+1)−PW is odd and cannot be divisible by the even d=210(t+1); the strict inverse endpoint is automatic. If Q≥PW, then E<PW≤Q, so the Q-row membership test is also unnecessary. The latter inequality is equivalent to σ(M)(P+1)>PW(d+1)−d.

An initially tempting refinement from the mod-4 excess condition reduces exactly to checking whether the computed Q is even, so it gives no additional exclusion once primality is tested. No actual same-deficiency large extension or odd weird witness is supplied here.
