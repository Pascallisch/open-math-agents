# Two-singleton net-defect test on the certified prefix

Internal exact calculation, 2026-12-07; not an E942 witness or Dot approval. The range below is deliberately small and does not repeat the external traversals. The one-step physical descent and its even failed successor remain recorded in terra-e942-prime-defect-descent.md.

Take the fully factored certified prefix

    V=317⁴·631·1423·1447·1453·1471·1531·1543·1319²,
    A=104 sigma(V), d=105V−A=74733972933804496973302869588781841.

Here gcd(A,d)=1. If q,r are distinct fresh primes and δ=105Vqr−104 sigma(Vqr), the exact factorization is

    (dr−A)(dq−A)=A(A+d)+dδ.

Thus 0<δ<d holds if and only if the two factors lie in the open product interval A(A+d)<xy<A(A+d)+d², both satisfy x=y=−A mod d, and their recovered q=(y+A)/d, r=(x+A)/d are distinct fresh primes. The same final integer must still pass the full sigma/gcd filters. Positive final defect forces both intermediate one-prime defects dr−A and dq−A to be positive, because appending a prime increases the divisor-sum index.

The first possible positive intermediate integer base is floor(A/d)+1=161927=193·839; it is composite. Hence for every feasible prime r the intermediate defect x=dr−A is strictly greater than d. With B=A(r+1), there is then at most one integer q whose final defect is strictly between 0 and d:

    q=floor(B/x)+1,   δ=xq−B.

Equivalently, if t=B mod x, a net improvement requires t>x−d; the t=0 case gives δ=x>d and fails. This remainder window is an exact test, not a heuristic.

The independent script checks every integer r in [161928,163417], not just primes or prefiltered candidates. Exactly twelve produce 0<δ<d; every one has an explicit proper divisor, printed in the output. Thus no prime first base in that interval works. Bases below 161927 already make the intermediate prefix nondeficient, and 161927 is composite. By symmetry, both prime bases in any distinct-fresh two-singleton net improvement of V must exceed 163417. The assertion remains true before applying the final output/gcd filters.

The earlier certified pair r=163417, q=17751121 reduces the defect relative to Vr but not relative to V. Its next unique strict-lowering base is the even integer 345874484812138. Those are retained as positive and failed controls; no conclusion is drawn for two bases both larger than 163417 or for other extension shapes.
