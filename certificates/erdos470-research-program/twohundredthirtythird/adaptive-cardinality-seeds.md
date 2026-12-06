# Ordinary interval seeds inside the fixed-residue first crossings

The [fixed-residue construction](../twohundredthirtyfirst/later-core-modular-obstruction.md) defeats uniformly bounded later cores and bounded rows. It does not defeat a number of selected primes growing with the starting point. Here two levels of controlled swaps recover an ordinary, not merely modular, interval. A separate amplifier then increases its width and allows it to propagate through the remaining tail. The result does not assert that the particular excess lies in the interval.

Fix an even integer \(M\ge2\) and an odd deficient \(H>1\). Starting at \(x\), take **every** prime \(1\bmod M\) in order until \(N=H\prod p_i\) first becomes abundant. Choose \(x\) after the prime factors of \(H\). For sufficiently large \(x\) these are strictly primitive abundant crossings, as in the earlier theorem. For any fixed \(C>1\), the full progression block \([x,Cx]\) occurs before abundance: its reciprocal sum is \(O_{C,M}(1/\log x)\), so the combined abundancy factor tends to one while \(I(H)<2\) is fixed.

We use the standard Siegel–Walfisz uniform prime number theorem for fixed powers of \(\log X\), in the form \(\pi(X;m,a)=\operatorname{li}(X)/\varphi(m)+O_{A,B}(X/\log^A X)\) for \((a,m)=1\) and \(m\le\log^B X\), with \(A,B\) arbitrarily fixed. In particular, for any fixed \(K\), each interval of length comparable to \(x/\log^K x\) inside a fixed positive dilation of \(x\) contains primes in any specified reduced class of a modulus \(O_M(\log x)\): the main term is \(\gg_M x/\log^{K+2}x\), and one takes \(A>K+2\). No bounded-gap or prime-tuple assertion is used. Constants and sufficiently large thresholds may be ineffective.

## First switch: a long interval on the lattice of step M

Pair consecutive primes from \(1\bmod M\) in \([x,5x/4]\) in disjoint pairs. There are \(\gg_M x/\log x\) pairs and their numerical gaps sum to at most \(x/4\). At least half the pairs have gaps \(O_M(\log x)\). Let \(n_d\) count these retained pairs with gap \(Md\), so \(d\ll_M\log x\). Choose \(d\) maximizing \(d n_d\). The harmonic bound \(\sum n_d\le(\max d n_d)\sum 1/d\) shows that, writing \(n=n_d\),
\[
 nd\gg_M x/(\log x\log\log x).
\]
Keep these \(n\) pairs only. Choosing exactly one prime in each yields all increments \(M d \cdot [0,n]\) over the sum of smaller endpoints.

If \(d>1\), choose \(r\pmod d\) such that \((r,d)=1\) and \((1+Mr,Md)=1\). For each prime \(\ell\mid d\) dividing \(M\), it suffices that \(r\not\equiv0\pmod\ell\). For each \(\ell\nmid M\), avoid \(0\) and \(-M^{-1}\pmod\ell\), possible since \(M\) is even and thus \(\ell\ge3\). The Chinese remainder theorem combines these choices. Take \(d-1\) disjoint windows of length \(L=x/\log^6x\) within \([3x/2,7x/4]\). In each select a prime \(u\equiv1\pmod{Md}\) in its first half and \(v\equiv1+Mr\pmod{Md}\) in its second half. Each pair is eligible, with positive increment \((v-u)/M\equiv r\pmod d\) in units of \(M\). These windows and the base pairs are disjoint. If \(d=1\), use no such windows.

Let \(T\) sum these \(d-1\) normalized increments, so \(T\le(d-1)L/M\). The \(d\) prefix switches realize all residues modulo \(d\) with representatives in \([0,T]\). Thus every integer \(t\in[T,nd]\) can first choose a prefix of these switches with the residue of \(t\) and then achieve the remaining nonnegative multiple of \(d\) by the base pairs. With \(F\) the baseline from both kinds of pair, this is a lattice interval \(F+M[T,nd]\) of span \(\gg_M x/(\log x\log\log x)\). All choices to this point have exactly the same cardinality; no ordinary interval is asserted.

## Second switch: an ordinary interval via nearby sums of two primes

Take \(M-1\) disjoint, positively separated slots in \([2x,9x/4]\), each of some fixed positive length proportional to \(x\) depending on \(M\). In slot \(i\) take two different primes \(a_i,b_i\equiv1\pmod M\). The sums \(a_i+b_i\) are separated by \(\gg_M x\). By the same prime theorem choose a prime \(c_i\equiv1\pmod M\) in \((a_i+b_i-L,a_i+b_i)\). For large \(x\) these prime choices are all disjoint, lie in \([x,5x]\), and use none of the earlier pairs. Switching \(\{c_i\}\) to \(\{a_i,b_i\}\) adds \(\eta_i=a_i+b_i-c_i\in(0,L)\) with \(\eta_i\equiv1\pmod M\). Write \(W=\sum_i c_i\) and \(U=\sum_i\eta_i\). Prefix switches supply all residues modulo \(M\) with shifts from 0 to \(U\). For each target in
\[
 [F+W+MT+U,\ F+W+Mnd],
\]
choose the triple prefix matching its residue relative to \(F+W\), then use the lattice interval for the remaining part. This interval is ordinary and has span \(\gg_M x/(\log x\log\log x)\), because \(MT+U=O_M(x/\log^5x)\). Only the second switch changes cardinality, by at most \(M-1\). The baseline cardinality is not uniformly bounded. Every prime used belongs to the first crossing, and only distinct primes are used in any representation. This explains precisely how the earlier fixed-cardinality obstruction is evaded.

## Multiplicative amplifier and exact fold

Let a finite ground set \(S\) of eligible divisors have attainable ordinary interval \(I\). Take two further distinct primes \(u<v\), not dividing any member of \(S\). For each \(s\in S\), select exactly one of \(us\) and \(vs\); the choices are distinct for distinct \(s\) and across the two rows. Restricting the set of \(v\)-choices to have sum in \(I\) produces exactly \(u\sum S+(v-u)I\) within the attainable set. If a disjoint ground set gives an ordinary interval \(J\) of span \(\ge v-u-1\), adding it joins the consecutive translates. The resulting interval has span
\[
 (v-u)\operatorname{span}(I)+\operatorname{span}(J).
\]
Use a new bare-prime reservoir for \(J\) in a disjoint fixed-dilation block. Take \(u\) and \(v\) from disjoint ordered slots of length \(D=x/\log^2x\), separated by \(D\), in a further block. They are both \(1\bmod M\), with \(D\le v-u\le3D\). Now \(\operatorname{span}(J)\gg_M x/(\log x\log\log x)\), which is greater than \(3D\) eventually. Thus after \(k-1\) amplifications, for any **fixed** integer \(k\ge1\), the ordinary seed has span
\[
 \gg_{M,k} \frac{x^k}{\log^{2k-1}x\log\log x}.
\]
The ground set uses squarefree products of at most \(k\) exterior primes. All required blocks end by \(C_k x\) for some constant \(C_k\), so all coins exist before the crossing. This does not conflict with [mandatory quotient degrees](../twohundredthirtysecond/essential-quotient-degrees.md): here the degree counts included fresh primes, and the seed only represents points in a specified interval, not the entire number \(N\).

For \(k=2\) the seed span exceeds any fixed multiple of \(x\). Let \(R\) be the product of the remaining progression primes past the seed blocks. The first of these primes is \(O_{M,k}(x)\), and successive eligible primes have ratio below two, by the same prime theorem. The seed can be folded through all of \(R\) with disjoint coins. If its interval is \([A,B]\) and the next prime is \(q\), the two copies provide \([A,B]+q[A,B]=[(q+1)A,(q+1)B]\) whenever \(B-A\ge q-1\). The new span is \((q+1)(B-A)\), which is at least \(q'-1\) for the following prime \(q'<2q\) and \(q\ge3\). Induction gives the exact interval \([\sigma(R)A,\sigma(R)B]\) of exterior-divisor sums. Each coin is a proper divisor of \(N\), since it omits \(H>1\). This proves the existence of an ordinary interval throughout the sparse progression countercontrol, but its translation and actual excess remain uncontrolled. A solution needs a target-aware overlap or another way of shifting this interval.

Director's construction; the first-abundance specialist independently checked the residue choices, use of short windows, harmonic bound, disjointness and amplifier. See the [independent audit](seed-audit.md) and [exact finite controls](check-seeds.out).
