# Two output-palette exclusions for odd abundant squares

**Theorem.** Let \(N\) be odd, square, coprime to 3 and abundant, and suppose \(\gcd(N,\sigma(N))=1\).

- If all primes of \(\sigma(N)\) are in \(\{1,5,7,11\}\bmod24\), then \(N>6\cdot10^{43}\).
- If all primes of \(\sigma(N)\) are in \(\{1,11,17,19\}\bmod24\), then \(N>2\cdot10^{45}\).

There is no fixed-rank, height or prime restriction. In particular, for any **odd** excess \(E\) with \(\gcd(N,E)=1\), the first conclusion applies if \(E=3u^2\), and the second if \(E=9u^2\). This covers all 3-free odd weird numbers of excess \(3^j\) for their respective bounds, even if the original number is not primitive. For \(j=1,2,3,4\), 3-freeness is automatic for odd weirdness, so it gives absolute exclusions at excesses 3, 9, 27 and 81. It does not exclude all intermediate excesses.

## Output inheritance and the exact two-palette shell

Take the smallest abundant **unitary** divisor of a hypothetical \(N\). It still is a 3-free odd square, and inherits the output palette and coprimality, because its divisor sum divides the original divisor sum. Each of its proper unitary divisors is deficient: an abundant one contradicts minimality and a perfect one greater than 1 contradicts coprimality. This argument requires unitary deletion rather than arbitrary lowering of a block exponent.

For an input prime \(p\ge5\) and even block height \(e\), compute each local sum modulo 24. A product of output primes in either splitting palette stays in that palette modulo 24. At every trial ordinary height also reject any local sum divisible by a certified forbidden odd prime through 503. From these necessary conditions, using exact lower weights \(p^{e_{\min}(p)}\), the minimum products of any seven distinct blocks are bounded below by
\[
 C_7^{(-6)}=620940722089805963211025,\qquad
 C_7^{(-2)}=20295857047114056802515625.
\]
These are deliberately relaxed weights checked by independent implementations. Compute all eligible bases below 10001. The seventh-smallest computed price is below \(10001^2\), so any untested prime costs too much to improve the bound. Check even heights through 60, replacing an empty list by the valid lower height 62. The relevant limiting index for at most six bases is at most \(323323/165888\).

Use \(P=100000\). If two or more full blocks of the minimal abundant unitary divisor have bases at least \(P\), remove all such blocks, leaving \(A\). Every removed height is even and at least two, so
\[
 A\le B/P^4<C_7,qquad I(A)>2(1-1/P)^4>323323/165888
\]
at both specified bounds \(B\); at most four exterior bases fit by size. However the size inequality and inherited weights allow at most six bases in \(A\). This contradiction excludes the complete multiple-large-prime region without an input cap.

## Exact enumeration independent of the excess

With at most one large prime, visit deficient unitary prefixes \(A\) by increasing base and even height. All nonterminal bases lie below \(P\). Every added nonterminal block \(p^e\) must leave room for a larger squared base, so \(p^e(p+2)^2\le B/A\). The smallest affordable squared bases also maximize the limiting index for any feasible distinct-base count, giving an integer upper-bound comparison. Inherited coprimality and local output tests safely cut further.

At a prefix write \(S=\sigma(A)\), \(d=2A-S>0\). A final block \(p^e\) can be abundant only if
\[
       \ell=2A-dp>0,qquad
       E(Ap^e)=\frac{\ell p^e-S}{p-1}>0 .
\]
The last base is therefore at most \(\min(\lfloor\sqrt{B/A}\rfloor,\lfloor(2A-1)/d\rfloor)\), even if it is outside the input table. Enumerate **every even final height** within the size bound. We do not stop at the first abundant exponent, because reducing a complete exponent is not unitary deletion.

The respective trees have 259 and 336 nodes. The maximum last-base caps in the actual prefixes are just 23 and 91, so all terminal bases are covered by the certified sieve. There are no qualifying final-prime tests in the first palette. In the second palette, 20 final-prime tests give 27 positive even heights. Five pass the small local filters and coprimality; all five have divisor sum divisible by 1093, certified prime by trial division and inert because it is 5 modulo 8. Thus none has the required output palette. Each exact inert-divisibility row is printed by [the independent enumeration](independent-any-three-excess.py).

## The consequences for odd excess

If \(\sigma(N)=2N+E\) with odd \(E\), then \(N=h^2\). If \(3\mid E\) and \(3\nmid N\), the divisor sum is nonzero modulo 3. Under \(\gcd(N,E)=1\) no divisor-sum prime \(r\) divides \(E\). Reducing \(\sigma(N)=2h^2+E\) gives \((2h)^2\equiv-2E\pmod r\), so quadratic reciprocity gives the first palette for \(E=3u^2\) and the second for \(E=9u^2\).

For \(E=3^j\), \(1\le j\le4\), suppose instead \(3\mid N\). If \(v_3(N)\ge j\), excess itself is a proper divisor (equality \(N=E\) would be deficient). If \(v_3(N)<j\), the only positive even possibility is \(v_3(N)=2\). Then \(13=\sigma(3^2)\) divides \(2h^2+E\); but \(-2\) is a nonsquare and 3 is a square modulo 13, giving a contradiction. This removes 3 from every odd weird candidate at those four excesses.

The independent native program for exactly these four \(E\) values gives the same node counts and also checks the terminating identity directly. At these small powers, every proper divisor of a 3-free square solution is deficient: an immediate predecessor \(N/p\) is nonsquare, so any positive excess there is even and at least two. The identity \(E=pE(N/p)+\sigma(H)\), \(H=N/p^a\), would give \(\sigma(H)\le71\), so \(H=1,25,49\); the only nontrivial cases at \(E=81\) require \(p\mid50\) or \(p\mid24\), both impossible by freshness and 3-freeness. A perfect predecessor likewise cannot have \(\sigma(H)\in\{3,9,27,81\}\). The exact terminal inverse \(\ell\sum_{i=0}^{e-1}p^i=d+E\) gives the single floor prime when \(\ell<d\); otherwise \(p\le E/d\le81\), completely covered by the extra finite loop. This explicit check is independent of the all-excess final-power enumeration.

## An unbounded dominant height-two exclusion

For any odd excess \(E\), if a full \(p^2\) dominates its cofactor \(M\) and \(p\ge E-3\), the normalized identity forces \(C=1\): \(C\) is odd and \(C\ge3\) would give
\[
 M-p^2\ge\big[p^2+(3-E)p+3\big]/2>0.
\]
Then \(M=Y^2\) and \(F=2Y^2+pE\) with \(F=p^2+p+1\). Modulo 8 this forces \(E\equiv1\pmod8\). For \(h=(E-1)/2\) it also gives
\[
          (p-h)^2-2Y^2=h^2-1.
\]
Any inert prime for 2 occurs to even valuation in the right side. If \(3\nmid M\), reduction at the inert prime 3 already forces \(E\equiv1\pmod3\), hence \(E\equiv1\pmod{24}\). For the four stated powers of 3 this is impossible. Every exceptional base \(p<E-3\) is checked with the exact inequality \(FC<2p^2+pE\), odd \(C\ge3\), and the square/co-prime conditions. There are 45 exceptional pairs altogether and none yield a square. Therefore a height-two block never dominates at these four excesses in an odd weird candidate, with no size restriction. At excess nine, the particular norm equation \((p-4)^2-2Y^2=15\) is also ruled out directly by the inert prime 5.

## Reproduction

Run `python -B independent-any-three-excess.py` for the independent all-excess result, and `python -B dominant-square-exceptions.py` for the finite small-prime part of the dominant height-two proof. The native source `three-power-exact.cpp` compiles with `g++ -O3 -std=c++20 three-power-exact.cpp -lgmpxx -lgmp -o /tmp/three-power-exact`. It takes the decimal bound, cutoff (100000), and selected excess as arguments. Its separate exact-power evidence appears in the four native outputs.

## Credit

Director derived the unitary-minimum and norm synthesis, wrote the two exact traversals and verified the five 1093 certificates. Team Nonexistence independently audited the structural and terminal rules and reran the inexpensive all-excess enumeration with matching results. The odd-palette arithmetic builds on the earlier R341 E3 floor. No candidate or general solution to Erdős 470(i) is claimed.
