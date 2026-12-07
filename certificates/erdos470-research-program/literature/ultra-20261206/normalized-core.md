# Actual square cores in the two-singleton low target

In the R379 branch write \(A=ah\), \(\sigma(A)=(2a-3)h\), \(\gcd(a,3)=1\), and \(N=Apq\), with the two fresh primes \(a+2\le p<q<2a\). The reduced abundance of \(A\) is exactly \((2a-3)/a\), and \(A\) is square. The two singleton primes obey
\[
 a(2p+2q+1)=3pq+3(p+q)+2,\qquad a\equiv7,11\pmod{12}.
\]
The cubical and singleton-square shapes have already been eliminated at every normalizer by R379. This note concerns actual cores and actual divisors for its remaining two-singleton shape. [R379 theorem and credits](../../threehundredseventyninth/RESUME.md)

## A necessary successor at a core base

Put \(c=v_3(A)=v_3(h)\). This valuation is even. Since \(ah\) is square, \(h/3^c\equiv a\bmod3\). Consequently the unit part \(\sigma(A)/3^c\equiv a(2a-3)\equiv-1\bmod3\). Write \(b_s=v_s(A)\) for each prime base. The 3-block has divisor sum 1 modulo 3. For \(s\equiv2\bmod3\) the height is even, so its divisor sum is also 1 modulo 3. For \(s\equiv1\bmod3\), write \(b_s+1=3^j k\), \(3\nmid k\). Its block divisor sum has 3-adic valuation \(j\) and unit part \(k\bmod3\). Indeed a length-\(k\) geometric sum at a base 1 mod 3 is \(k\bmod3\). Each factor of length three has the form \(1+x+x^2\equiv3\bmod9\) at \(x\equiv1\bmod3\). Thus
\[
 \sum_{s\equiv1(3)} v_3(b_s+1)=c,\qquad
 \prod_{s\equiv1(3)} (b_s+1)/3^{v_3(b_s+1)}\equiv-1\pmod3 .
\]
In particular some actual base \(s\equiv1\bmod3\) has an odd prime divisor \(d\equiv5\bmod6\) of \(b_s+1\), and has height at least 4. This excludes all squarefree roots of normalized-deficiency-three cores at unrestricted rank, even when 3 divides \(h\). It does not use primitivity.

## Complete exact test at a fixed exterior profile for a least odd weird number

At a least odd weird number every proper divisor is deficient. A perfect or semiperfect divisor makes every multiple semiperfect; an abundant nonsemiperfect proper divisor would be a smaller odd weird number. Here
\[
 I(N)=2+\frac{a-1}{apq}.
\]
For an exact block \(z^j\Vert N\), \(I(N/z)=I(N)(1-1/\sigma(z^j))<2\), hence every such block satisfies
\[
              \sigma(z^j)<\frac{2apq+a-1}{a-1}.
\]
Cohen's Remark 1, p. 125, gives this strict inequality for primitive abundant inputs in its equivalent excess form. This is the only use of least-counterexample primitivity here. At a fixed exterior profile it bounds both the available unknown bases and their unknown exponents. [G. L. Cohen, *On primitive abundant numbers*](https://doi.org/10.1017/S1446788700019819)

Start with the empty assignment of core blocks. At a node let \(T\) be their full product. The required index for the coprime rest of \(A\) is \((2a-3)T/[a\sigma(T)]\). If this is below 1 reject, and at equality the only possible rest is 1. Otherwise the ratio is strictly between 1 and 2 and has a reduced denominator \(b>1\). Each prime divisor \(z\mid b\) must be an unassigned base of the rest. Choose any one and search all even heights at least \(v_z(b)\) consistent with the displayed strict cap. Reject if the forced base is already assigned or exterior. Along every branch the number of distinct assigned primes increases, and the cap bounds the whole base universe. This proves finite exact termination without a limit on rank, \(h\) or \(A\). Pollack's §4 proof also peels a unitary component supported on the reduced denominator of \(\sigma(n)/n\), and updates the denominator using its divisor sum. His Theorem 4.1 gives a uniform subpower count through a size cap for each prescribed reduced denominator. The strict index below 2 and the primitive component cap here turn the denominator update into a finite support search. [Pollack, Theorem 4.1 and proof, pp. 8–9 in the author version](https://www.pollack-math.net/combined3.pdf#page=8) · [Pollack–Pomerance, Lemma 4.1, uniform denominator statement](https://math.dartmouth.edu/~carlp/btran10.pdf#page=18)

If \(a\) itself is prime, \(a^2\Vert A\) under the cap: \(p,q<2a\) and \(a\ge7\) give \(a^4>(2apq+a-1)/(a-1)\). Therefore \(\Phi_3(a)\mid Sh\). The identity \(4\Phi_3(a)=(2a-3)(2a+5)+19\) shows \(\gcd(\Phi_3(a),S)\mid19\). For example \(a=467,p=503,q=811\) has \(S=931\), \(\Phi_3(467)=19\cdot11503\), forcing \(11503^2\mid A\) in contradiction to the cap.

Two opposite-order exact searches found no such least counterexample at **any \(a\le100000\)**. Both produced 106 formal exterior profiles with the same sorted row digest. The first factors
\[
  (3p-S)(3q-S)=4a^2-9a+3
\]
for each \(a\), takes the larger forced prime at each inverse node, and skips 15 profiles already covered by the direct physical repair at 5. Its 91 remaining profiles cost 417 nodes. The second orders by prime \(p<2a\le200000\), factors
\[
       (3(p+1)-2a)(2p+2q+1)=6p^2+3p-1,
\]
and takes the smallest forced denominator prime with an independent rational recursion. It runs all 106 profiles and finds no cap-eligible square core. The second solver's synthetic positive control recovers \(3^2 5^2\) at required ratio \(403/225\) and integer component cap 31, and excludes it at 30. Neither inverse bound applies to every imprimitive weird multiple. [Primary code](primitive-denominator.py) · [Receipt](primitive-denominator.out) · [Independent code](primitive-denominator-replay.py) · [Receipt](primitive-denominator-replay.out)

## Physical repair beyond the single residue at 5

Let \(R\) be the squarefree kernel of \(a\). Then \(R\mid h\). Let \(Y(aR)\) contain all sums of distinct positive divisors of \(aR\). If
\[
          x,y\in Y(aR),\qquad px+qy=kR,\qquad 2\le k\le a-1,
\]
the target is represented for **every** allowed core \(A\), irrespective of primitivity. Indeed the scaled coins \((h/R)p d\) for \(d\mid aR\) are divisors of \(Ap\); the corresponding \(q\)-row is disjoint, and both rows are disjoint from the core. Their sum is \(hk\). The core supplies \(h(a-1-k)\) in its proper-divisor lattice.

The finite test takes all reachable \(x,y\le\lfloor (a-1)R/p\rfloor<R\). For each reachable \(y\le (a-1)R/q\), the congruence fixes \(x\bmod R\) uniquely and we check the actual target range. This gives 27 affirmative repairs among the 106 formal profiles, including all 15 with 5 dividing the kernel. A genuinely different repair is \(a=14399, p=19157,q=19237,R=119\). Here \(x=35=7+11+17\) and \(y=7\), and these are distinct available divisors within each row. The two rows give \(k=6766\), so the old proper divisors supply the remaining \(7632h\). [Algorithm](kernel-shell-repair.py) · [Exact controls](kernel-shell-repair.out) · [Earlier two-coin and complementary repairs](../../threehundredseventyninth/singleton-repairs.md)
