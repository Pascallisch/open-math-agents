# Seven blocks with an odd output prime other than 79 when 631 is absent

Let \(Q\) satisfy \(104\sigma(Q)=105Q+157\), with \(317\mid Q\), \(631\nmid Q\), and all other prime divisors exceeding 942. In \(Q/317^e\), \(317^e\Vert Q\), at least seven distinct complete prime-power blocks have a divisor sum divisible by an odd prime other than 79. The seven blocks may supply overlapping output primes. The result places no upper bound on the number, bases, or heights of the other blocks.

The [preceding proof](output-suppliers.md) rules out five or fewer such blocks. If there are six, all six bases lie among the 15 primes in \([947,1040]\), while 8191 and 10111 occur as exact singletons outside those six. Each remaining block has output supported on 2 and 79. Its only possible forms are a singleton at \(p=2^a79^b-1\), \(a\ge1,b\ge0\), or an even-height block with \(h\in\{2,12\}\) and \(\sigma(p^h)=79^k\). The rest of the proof rules out six using exact intervals.

## Infinite tail

For the singleton forms take \(1\le a\le120\), \(0\le b\le22\). Within this finite rectangle retain forms \(p>942\) distinct from 8191 and 10111 passing the necessary congruences \(x^{p-1}\equiv1\bmod p\) for \(x=2,3,5,7,11\). This gives a superset, so primality certification of its members is unnecessary. Separate the resulting 14 entries at most \(10^{14}\). Those values permit independent absent/present branches at index \(1+1/p\). In the tail use the sum of \(1/p\) over all the other retained entries, plus
\[
 2\cdot2^{-120}\frac{79}{78}+\frac{2}{78\cdot79^{22}}.
\]
This bounds both omitted infinite strips because \(1/(2^a79^b-1)\le2/(2^a79^b)\).

For either even height \(h\), all \(k\le25h\) are checked directly with the unique potential base \(p=\lfloor(79^k)^{1/h}\rfloor\). None gives an eligible equality. For larger \(k\), group by \(\lfloor k/h\rfloor\) as in the preceding proof. Their combined reciprocal contribution is at most \(28\cdot79^{-25}\cdot79/78\). All three parts and the finite retained tail have total \(<\rho=4\cdot10^{-15}\), checked with rational arithmetic. The index product of any number of these tail blocks is consequently at most \((1-\rho)^{-1}\). This includes arbitrary even heights in the six source blocks and arbitrary eligible tail blocks with no rank bound.

## Exact interval test

For each of the \(\binom{15}{6}=5005\) six-element base sets \(S\), put \(M=105\cdot157\cdot8191\cdot10111\cdot317\prod_{p\in S}p\). The equation implies \((\sigma(Q),M)=1\). Indeed any prime of \(Q\) dividing \(\sigma(Q)\) must divide 157, which the support excludes. Reduction modulo 157 separately gives \(104\sigma(Q)\equiv105Q\ne0\bmod157\), and reduction modulo any prime of 105 gives \(104\sigma(Q)\equiv157\ne0\). Thus for each \(p\in S\cup\{317\}\) omit heights \(h\) with \((\sigma(p^h),M)>1\). Omitting these heights requires no information on the fourteen optional singletons.

Give each remaining base its smallest admissible height \(h_p\) and set \(Q_0=8191\cdot10111\prod p^{h_p}\). The required index lies in
\[
 \left(105/104,\quad 105/104+157/(104Q_0)\right].
\]
At current admissible height \(h\), an unfixed block contributes in the closed interval from \(I(p^h)\) through \(p/(p-1)\). A fixed block gives its exact index. An unselected optional singleton contributes from one through \(1+1/p\); after splitting its branch becomes exactly absent or present. Multiply these intervals by the mandatory singleton indices and the tail bound. Discard only when the computed interval misses the required interval.

At each remaining node split a widest relative uncertainty. For an unfixed height the excess of its saturation over its minimum, measured in units of its minimum index, is \(1/(p^{h+1}-1)\). Its two branches are exactly \(h\) or at least the next admissible height. An optional singleton has relative uncertainty \(1/p\). For numerical termination the code can leave a box unresolved if the best height uncertainty is \(<\rho/1000\) and no singleton takes precedence; a box left this way is explicitly counted. The actual E942 run reached zero such boxes.

Of 5005 starting intervals 42 met the target. The certificate then used 140 absent/present splits and 48 height splits; \(5005+2(140+48)=5381\) tested intervals. Zero survived. A planted control using two optional prime singletons recenters the target at the actual shifted index of a known integer, and retains one unresolved box. The tiny irrational-looking gap is never estimated by floating point.

Team Existence lead derived the tail and interval closure. Independent director or Dot replay is pending. From this directory run `python -B six-output-closure.py | diff -u six-output-closure.out -`. [Source](six-output-closure.py) · [Receipt](six-output-closure.out)
