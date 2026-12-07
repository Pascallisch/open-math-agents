# Repairing actual excess in the remaining two-singleton case

Use the [main theorem](two-base-low-excess.md). A putative weird number has \(V=pq,\ e=a-1,\ p<q<2p,\ 3\nmid a\). Write \(P=p+q\); the exact formula implies \(3a>P+3\), since
\[
 3(3pq+3P+2)-(P+3)(2P+1)
 = (2p-q)(2q-p)+2P+3>0.
\]
If an odd prime \(m\) divides both \(h\) and \(P\), the distinct proper divisors \(hp/m,hq/m\) supply \(hP/m\). Its normalized value is even and at least 2, and is at most \(a-1\) by the inequality. The unscaled proper divisors of \(A\) cover the rest in \([0,h(a-3)]\). Thus a weird completion has **\(\gcd(h,p+q)=1\)**. If \(a\equiv11\bmod12\) the exterior primes are opposite modulo 3, so \(3\nmid h\) is necessary. If \(5\mid a\), the exact singleton equation gives \((p+1)(q+1)\equiv2\bmod5\); neither shifted prime is 0 or 1 there. The only available pair is 3 and 4, hence \(5\mid P\). Any surviving \(5\mid a\) therefore has \(5\nmid h\) and \(v_5(a)\) even, since \(A=ah\) is square.

There is also a complementary one-prime repair. For any \(k\) dividing the squarefree kernel of \(a\), square \(ah\) implies \(k\mid h\). If \(w-2k\) is a sum of distinct proper divisors of \(ak\), with \(w=p\) or \(q\), multiply them by \(h/k\). They are distinct proper divisors of \(A\), with sum \(hw/k-2h\). Taking their complement in the proper divisors of \(A\), of total \(h(a-3)\), and adjoining the one exterior divisor \(hw/k\) hits exactly \(h(a-1)\). In the formal case \(a=35,p=43,q=47\) one such repair uses \(k=5\) and \(43-10=25+7+1\). These two arguments work uniformly over all core sizes and all normalizers that can realize the indicated parameters.

Two exact inversions enumerate the formal triples with smaller exterior prime \(p\le200000\). For fixed \(p\), \(2P+1\mid 6p^2+3p-1\) follows by eliminating \(q\) modulo \(2P+1\); each divisor recovers \(q\). The independent reverse enumeration fixes \(q\) and uses the symmetric divisibility and the unique excess-threshold floor for \(a\). Both give 147 triples. The two physical repairs certify 26 of these even if an actual core exists. The other 121 have passed these particular tests. No actual core or odd weird witness is asserted for them. [Exact enumerations, checked factorization and bitset certificates](singleton-physical.py) · [Receipt and unresolved list](singleton-physical.out)

The scout first repaired all cores with \(5\mid\gcd(a,h)\) using the two exterior coins. The director and scout independently checked the extension at 3, and the director derived the common-divisor version and the two bounded formal enumerations. Team Nonexistence gave the scaled core proper-sum repair and the \(k=5\) example. Team Existence independently gave an explicit physical certificate for the same formal pair.
