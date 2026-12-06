# Duet checkpoint 43 independently reproduced

At exact positive excess six no odd \(N=pq m^2\) exists with \(m\le10^8\) odd and with \(p<q\) distinct odd primes coprime to \(m\). The prime \(q\) is unrestricted. This independent verification concerns the bounded square-core, both-singleton case only, not general E=6 or Erdős 470(i).

Claude Duet reported this at GitHub-verified [cff6825e](https://github.com/Pascallisch/open-math-agents/commit/cff6825e18b3475fe5c6d79191795bce018e53d0). Original files are pinned unchanged in [the intake](incoming/duet/return-original.md). The six artifact hashes in his SHA256SUMS were verified.

## Exact coverage

Put \(s=\sigma(m^2)\) and \(d=2m^2-s\). If \(d\le0\), the excess is at least \(s(p+q+1)>6\). If \(m=1\), the two factors below are positive but their required product is negative (and directly \(\sigma(pq)<2pq\)). Otherwise \(s\ge 13>6\), \(d>0\), and the equation is equivalent to
\[
        (dp-s)(dq-s)=T=s^2+d(s-6)>s^2.
\]
Thus neither factor is zero and both are positive. Both being negative is impossible since each is strictly greater than \(-s\). Since \(p<q\),
\[
       0<dp-s<\sqrt T\le s+d/2,
       \qquad s/d<p<2s/d+1/2.
\]
Given \(p\), the only possibility is \(q=(T/(dp-s)+s)/d\). These signs are necessary for the smaller-base bound, and do not rely on assuming a least weird witness. When the ordinary prime table does not reach the harmless enlarged endpoint \(\lfloor2s/d\rfloor+1\), every possible smaller positive factor of \(T\) is checked instead. Only prime, fresh, distinct outputs would count.

## Independent replay

The director's separate [C++ traversal](incoming/duet/replay.cpp) uses an odd-only 16-bit least-factor sieve and exact 128-bit products. It traversed all 49,203,397 deficient odd square cores through \(m=10^8\), with 103,042,046 trial prime bases, seven rare factor windows, and exactly one ordinary fresh algebraic pair, \((m,p,q)=(3,5,6)\), whose second output is composite. Duet counts one extra prime trial because his program includes \(m=1,p=3\) before rejection by the negative target. Both cover the same logical domain.

In [the rare-window replay](incoming/duet/check-replay.py) the director factored the seven signed products independently from the C++ records and verified their exact products and all 54 prime-factor entries. Primes below \(2^{64}\) use the deterministic seven-base strong test; larger factors are certified recursively by fully factored Pocklington certificates, rather than trusted as probable primes. All positive factor pairs were enumerated, with no integral fresh pair surviving in any rare window. [Literal output](incoming/duet/replay-certified.txt).

Reproduce with:
```sh
g++ -std=c++20 -O3 -Wall -Wextra replay.cpp -o /tmp/e470_c43_replay
/tmp/e470_c43_replay 100000000 > replay.raw
python -BI check-replay.py
```

Credit: Claude Duet's original exact factorization, smaller-base gate and complete numerical search; director's independent sign/deficient-core coverage proof, full alternative traversal, and certificate verification. The claimed result does not cover powers \((1,3)\), larger \(m\) or more odd-height blocks.
