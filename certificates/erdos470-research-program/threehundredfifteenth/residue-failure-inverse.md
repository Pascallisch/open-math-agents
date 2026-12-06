# Failure of a circular divisor-row bridge forces a short congruence

Suppose the proper divisors of an odd seed \(H\) attain all of the integer interval \([g,g+B]\) by distinct subset sums. In [R226](../twohundredtwentysixth/cyclic-residue-rows.md), attaching rows with distinct multipliers \(1,u,q\) coprime to \(H\) turns a circular covering modulo \(u\) into a sufficient semiperfection test. The inverse below shows that failure of the modular part is restricted to explicit congruences. It is not an inverse to semiperfection itself.

## Inverse and an explicit count for any anchor modulus

Let \(u\ge2\), \(0\le B<u\), \(1\le K<u\), \(\gcd(q,u)=1\), and \((K+1)(B+1)>u\). Set \(L=u/(K+1)\) and \(J=\min(K,\lceil u/(B+1-L)\rceil-1)\). If the longest circular gap of
\[
                      \{0,q,2q,\ldots,Kq\}\pmod u
\]
exceeds \(B+1\), then there are integers \(a,m\) with
\[
  \gcd(a,m)=1,\quad 1\le m\le J,\quad
                    0<|mq-au|\le\lfloor L\rfloor.          \tag{1}
\]
Indeed the \(K+1\) circular points are distinct. One pair bounding a shortest gap, allowing wrap-around, gives \(1\le m\le K\) and \(0<|mq-au|\le L\). Reducing the pair \((a,m)\) by its gcd preserves the nonzero bound and only lowers \(m\). By the rational-grid argument of R226, taking the first \(m\) entries gives maximum circular gap at most \(u/m+|mq-au|\). Their inclusion in the first \(K+1\) points can only decrease that gap. A failure therefore gives \(u/m+L>B+1\), exactly the strict endpoint in \(J\).

The number of unit residue classes \(q\bmod u\) failing this test is at most
\[
                        2\lfloor L\rfloor J.               \tag{2}
\]
For fixed \(m\), put \(d=\gcd(m,u)\). Only nonzero integers \(\lambda\) divisible by \(d\), with \(|\lambda|\le\lfloor L\rfloor\), can occur on the right of \(m q\equiv\lambda\bmod u\). There are \(2\lfloor\lfloor L\rfloor/d\rfloor\) choices of \(\lambda\), each giving at most \(d\) classes. Hence at most \(2\lfloor L\rfloor\) classes per \(m\), even with a composite anchor. This is a cover of the exceptional classes, not an equivalence for each class in the cover.

## A generic bridge for distant prime rows

Let \(Q\ge u\) and choose
\[
                 K=\left\lfloor\frac{(u+1)B+1}{2Q}\right\rfloor-1.
\]
For \(q\in[Q,2Q]\) and valid \(K\ge1\), one has \(K\le B-1\) and the R226 shifted windows join, since \((u+1)B-qK+1\ge q\). Outside the exceptional congruence classes, the normalized attainable interval is
\[
                        [qK,(1+u+q)B-qK].
\]
It translates by \((1+u+q)g\), plus any auxiliary sum from proper divisors disjoint from all three rows. In an abundant number \(N=HV\), where \(u,q\) are distinct divisors of \(V\) and \(\gcd(H,V)=1\), actual excess in this interval gives semiperfection.

Along sequences with \(B<u\le Q\) and \(B^2/(Q\log Q)\to\infty\), these \(K\) are eventually valid and \(L=O(Q/B)=o(B)\), \(J=O(u/B)\). There are \(O(uQ/B^2)\) exceptional residue classes and \(O(Q/u+1)\) representatives from each class in the dyadic interval. Thus the number of prime \(q>u\) that fail circular coverage is at most \(O(Q^2/B^2)=o(Q/\log Q)\). By the prime number theorem this is a vanishing proportion of those primes. Since a prime \(q>u\) is a unit modulo \(u\), this estimate needs no theorem about primes in variable progressions. The same bound \(O(Q^2/B^2)\) applies to failure among unit integers \(q\).

In particular, a potentially non-semiperfect abundance crossing in the certified target window forces the actual \(q\) to occur on the short list of congruences (1). Nothing here forces the actual abundance crossing to hit the target window: \(qK\) is a real lower endpoint and can exceed the excess.

## A literal divisor control and the scope

For \(H=105,\ g=18,\ B=51,\ u=67,\ Q=90,\ q=149\), take \(K=18\). The inverse bounds are \(J=1\), \(\lfloor L\rfloor=3\). The residue \(q\bmod u=15\) lies outside the short list, so the normalized interval \([2682,8385]\) is attained. In the previously used strictly primitive abundant integer \(N=13{,}626{,}795=H\cdot13\cdot67\cdot149\), the excess is \(164010\). With auxiliary \(F=149745+1937+65=151747\) from three distinct proper divisors outside the selected rows, the normalized target is \(164010-F-217\cdot18=8357\), in the certified interval. The replay constructs its subset directly. This is a new inverse-based certificate for an old actual control, not an independent discovery of that number.

Director derivation from R226's circle and rational-grid theorems; the original R226 chosen-target recursion and independent audit were by the First-Abundance specialist.
 The specialist independently verified the inverse, composite-modulus count and prime-density consequence, and checked all 108,397 bounded parameter cases in a separate replay.
