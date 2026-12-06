# The full-progression first crossings reduce to polynomially small excess

Fix an even integer \(M\ge2\) and a deficient odd \(H>1\). Take every prime \(1\pmod M\) in increasing order starting at \(x\), where \(x\) exceeds every prime factor of \(H\), until \(N=HP\) first becomes abundant. Put \(E=\sigma(N)-2N\). For all sufficiently large \(x\), a weird member of this family would have to satisfy
\[
 0<E<C_M\,x^4/\log x
\]
for a constant \(C_M\) depending on \(M\), with the sufficiently-large threshold also allowed to depend on \(H\). In particular this is a polynomial **upper** bound on the surviving excess despite the much larger size of \(N\). No conclusion is asserted for arbitrary subsequences of progression primes or for the surviving low-excess window.

## Completing the proper-divisor center of a large starting block

Use the [degree-three seed theorem](../twohundredthirtythird/adaptive-cardinality-seeds.md). Take \(P_0\) to be the product of all eligible primes in \([x,Cx]\), with \(C=C_3\) fixed large enough to contain every seed block. For large \(x\) this entire block is part of the deficient prefix. Write \(n=\omega(P_0)\asymp_M x/\log x\). From its proper divisors take the degree-three ground set \(G\) of the seed theorem, of size \(O_M(x/\log x)\) because there are only finitely many switches and amplifications per base pair or triple. All its coins use at most three exterior primes, which is less than \(n\). The attainable ordinary interval \([A,B]\) on \(G\) has span \(\gg_M x^3/(\log^5x\log\log x)\), and \(\sum G=O_M(x^4/\log x)\), by the size of \(G\) and the upper bound \((Cx)^3\) for a coin.

If one has an ordinary interval of span \(W\), adding a distinct unallocated coin \(v\le W+1\) with a choice to use it or not keeps the lower endpoint and increases the span by \(v\). We can add **all** unused proper divisors of \(P_0\), grade by grade, where grade means the number of included primes.

- The initial span exceeds \((Cx)^2\), so absorbs all unused coins in grades 0–2. The unused grade-2 mass is \(\gg_M x^4/\log^2x\): each coin is at least \(x^2\) and there are at least \(\binom n2-|G|\). This exceeds \((Cx)^3\), so absorbs all unused grade 3. Their mass is \(\gg_M x^6/\log^3x\), by the corresponding \(\binom n3-|G|\) bound, and this exceeds \((Cx)^4\).
- Now consider a next coin \(d\) of grade \(j+1\), where \(j\ge4\) and \(j+1\le n-1\). All grade-\(j\) coins are outside \(G\) and have already been absorbed, so their mass is part of the current span. For \(j+1\ge2C\sqrt x\), fix an exterior prime \(u\mid P_0\) not dividing \(d\), which exists because \(d\ne P_0\). Deleting each pair of primes from \(d\) and inserting \(u\) gives \(\binom{j+1}{2}\) distinct grade-\(j\) coins, each \(\ge d/(C^2x)\). Their mass alone is at least \(d\) for sufficiently large \(x\). If \(j+1<2C\sqrt x\), the entire grade-\(j\) mass is \(\ge x^j\binom n j\ge x^j(n/j)^j\). Here \(n/(Cj)\gg_M\sqrt x/\log x\), and \(j\ge4\) gives \((n/(Cj))^j>Cx\) eventually, uniformly in this range. The mass therefore exceeds \((Cx)^{j+1}\ge d\). Both cases enable the extension.

Writing \(s_0=\sigma(P_0)-P_0\), the resulting interval is \([A,B+s_0-\sum G]\). Hence it contains the center \([g,s_0-g]\) for \(g=\max(1,A,\sum G-B)\). This satisfies \(g=O_M(x^4/\log x)\). Also
\[
 s_0\ge P_0\sum_{p\mid P_0}\frac1p\gg_M \frac{P_0}{\log x}.
\]
The center uses proper divisors of \(P_0\), always omitting the coin \(P_0\) itself. This permits a much greater interval width than the seed ground set alone, while the left fringe grows only polynomially.

## Optional tail rows keep the lower endpoint fixed

The largest prime \(q_*\) of \(P\) is at most \(x^D\) for a fixed \(D=D_{H,M}>1\). Indeed the prime number theorem in the fixed class gives a reciprocal sum from \(x\) to \(x^D\) tending to \((\log D)/\varphi(M)\). The sum of squares of these reciprocals is \(o(1)\), so the logarithm of their abundancy product has the same limit. Choose \(D\) so the product times \(I(H)\) eventually exceeds two.

In an interval \([g,U]\) already attainable, introduce a fresh prime \(q\) by using the unscaled row and **either no scaled-row coins** or the scaled copy of the same interval. Translates from the scaled copy join because \(U-g\ge q-1\). Their combined interval \([(q+1)g,(q+1)U]\) and the skipped-row interval \([g,U]\) join whenever \(U-g\ge qg-1\). The new interval is consequently \([g,(q+1)U]\). Every coin in the scaled copy is distinct from unscaled coins since \(q\) is fresh. In particular a prime factor never repeats in this first-crossing family.

The starting span \(s_0-2g\) exceeds \(q_*g\) for large \(x\), since \(P_0\ge x^n\) and \(q_*g\) is polynomial in \(x\). Thus each step is valid; the lower endpoint remains \(g\) and the upper endpoint only grows. If \(R=P/P_0\), we obtain the attainable interval
\[
 [g,\ \sigma(R)(s_0-g)].
\]
All its ground coins omit \(H>1\), so they are proper divisors of \(N\). Fold order does not matter here, and there is no dependence on the number of remaining primes.

For a transfer to a non-full tail, the exact primewise criterion is simply \(U-g\ge qg-1\) at each step; a global polynomial bound on the largest prime is not necessary. For example, it suffices to have the first tail prime meet this bound and have each successive base at most twice its predecessor. Indeed the new span is \((q+1)(U-g)+qg\ge2qg-1\) for \(q\ge2\), \(g\ge1\) and \(U-g\ge qg-1\). Once the fold runs to completion, the same target test uses only the actual bound \(E/P<2H/q_*\) and \(s_0-g\ge2HP_0/q_*\).

## Applying the exact first-crossing excess

The final prime \(q_*\) was appended to a deficient predecessor, so \(I(N)<2(1+1/q_*)\) and \(E/P<2H/q_*\le2H/x\). The attained upper endpoint is at least \(R(s_0-g)\gg_M P/\log x\). For large \(x\) it exceeds \(E\). If \(E\ge g\), the interval gives an exact proper-divisor representation of \(E\), whose complement represents \(N\). Therefore a weird crossing would require \(E<g\), as claimed. Existence of a modular match in the remaining window is no substitute for this exact step, and no claim is made here that such an excess can or cannot occur.

Director's proof, with separate first-abundance review. The [finite control](check-ap-crossing.out) applies the exact center and optional fold at the actual first crossing over \(H=3\), \(x=29\), \(M=4\), with 175 exterior primes ending at 2441. Its 510-digit excess is inside the attained interval. The finite center is computed exactly by bitset and sorted single-coin absorption, independently of the asymptotic seed.
