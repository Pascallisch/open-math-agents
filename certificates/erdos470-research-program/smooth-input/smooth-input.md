# All prime powers on a bounded input-prime list

4 December 2026. Every odd abundant integer whose prime divisors are at most 31 is a sum of distinct proper divisors. The certificate covers arbitrarily large inputs, every exponent and every positive excess. The 1,479 listed odd primitive abundant integers, each with an explicit omission, are all the minimal abundant divisors on these primes. The largest equals 292210459765634328314801626540200511773. Team Nonexistence first independently computed the 31 and 37 bounds and their primitive counts with its own rational box enumeration. The static 31 table and two distinct checks below give independently reproducible verification and require no external search bound. [Earlier code](../nonexistence/check_input_smooth.py) · [Earlier 31 and 37 results](../nonexistence/input-smooth-check.txt)

For an abundant \(w\), put \(E(w)=\sigma(w)-2w\). If distinct proper divisors sum to \(E(w)\), the complementary proper divisors sum to \(w\). Multiplying this representation by \(N/w\) proves semiperfectness for each multiple \(N\). Given a candidate \(w\), a proof therefore consists solely of checking its factorization and a list of distinct proper divisors. The [static table](smooth-input-31-certificates.txt) has one \(w\) followed by the omission list per line.

The first program assigns to each prime either a fixed exponent or a minimum exponent. The lower abundancy index is the ordinary divisor index at the lower corner. In the upper index every unbounded axis at \(p\) contributes \(p/(p-1)\). If the upper index is at most 2 the entire box has no abundant members. If the lower corner is nondeficient, the program greedily deletes individual primes while that condition persists, then exhibits and checks an omission for the resulting divisor. Otherwise split an unbounded exponent at its present minimum. It either equals that minimum, or increases by one. Choosing the smallest \(p^{e+1}\) for this split ensures every axis that remains unbounded on a hypothetical infinite undecided path tends to infinity. After the last coordinate fixing its lower index would eventually exceed 2 whenever the limiting index does. This proves finiteness. The actual run visited 6,281 nodes with 1,488 representation-bearing leaves. It used at most 68 coins and individually checked all 221 leaves above \(10^{21}\). [First cover](smooth-input.py) · [Counts and witnesses digest](smooth-input-31.txt)

The second program reads the static table, checks its prime factorizations by trial division, and checks every certificate afresh. It also verifies that deleting any input prime leaves each listed integer deficient. It then processes the primes once each, in increasing order. For a remaining candidate divisor with exponent profile \(a\), the divisibility decision changes at the current prime precisely when the input exponent reaches \(a_i\). Partition that axis at its distinct candidate thresholds, with the final interval unbounded. A box is covered once an eligible candidate requires no further positive coordinates. A box has no abundant input once its limiting index is at most 2. No other terminal condition is accepted. This independently shows every odd abundant input in the entire alphabet has a listed divisor, using 2,376,203 finite coordinate boxes. SHA-256 of the static table is `3be27bdfc9a207116ecc1452d7bd2a107da7ca9f2d49232d1bd751be169ef841`. [Independent cover](smooth-input-cover.py) · [Independent exact results](smooth-input-cover-31.txt)

Both 31 replays require only Python's standard library.

```sh
python smooth-input.py 31 /tmp/smooth-31-witnesses.txt
python smooth-input-cover.py 31 /tmp/smooth-31-witnesses.txt
python smooth-input-cover.py 31 smooth-input-31-certificates.txt
```

## Exterior prime factors of arbitrary size

For any odd weird \(N\), let \(H\) be its complete part supported on the odd primes up to 31. It is deficient, since otherwise it either has the preceding certificate or is perfect, and its multiples would be semiperfect. All deficient \(H\) lie in the 1653 terminal deficient boxes of the first enumeration. Their largest upper index is
\[
 u=10882763942400/5441381982751.
\]
It is achieved at the single integer \(h=734559360761471245=5\cdot7^2\cdot11^5\cdot13\cdot17^3\cdot19\cdot23^2\cdot29\); the unique top box has every exponent fixed. The second-largest limiting index is \(v=35439483286795673952/17719741694565521611\). Dickson's saturated-prime argument is the historical antecedent for replacing unrestricted exponents by their limiting factors. The exact numerical extrema and omission below come from the finite certificate. [Dickson, *Finiteness of the odd perfect and primitive abundant numbers with n distinct prime factors*](https://doi.org/10.2307/2370405)

Abundance implies \(\prod_{q\mid N,\ q>31}(1-1/q)<I(H)/2\). Since that product is at least one minus the sum of the reciprocals, every odd weird number would satisfy
\[
 \sum_{q\mid N,\ q>31}1/q>11551/5441381982751 .
\]
If its least exterior prime is larger than \(2k/(2-v)\) for \(k\) distinct exterior primes, only the single core \(H=h\) can occur.

At \(k=1\) there is an additional exclusion: any odd weird integer having exactly one prime greater than 31 must have that prime at most **346307280**. Suppose otherwise. Then \(H=h\) and saturation forces the exterior prime \(q\le471074537\); this last endpoint is \(2437\cdot193301\). For \(346307281\le q\le471074536\), let \(d=2h-\sigma(h)=3118654490\). The excess of \(hq\) satisfies \(16\le\sigma(h)-d q\le s(h)-16\). The first 20 proper divisors of \(h\) total 1032 and their subset sums cover \([16,1016]\). Each of the remaining proper divisors is at most one plus the width of the current interval: adding it extends this interval until it contains \([16,s(h)-16]\). Hence \(hq\) is semiperfect and so is \(hq^a\) for every \(a\ge1\). [Exact finite margins and interval proof](smooth-input-exterior.py) · [Replay results](smooth-input-exterior.txt)

## An entire deficient core with two unrestricted exponents

Put \(M=5\cdot7^4\cdot11^5\cdot13^6\cdot29\cdot31^3\). For every \(H=M17^a19^b\), \(a,b\ge0\), all the integers from 34 to \(s(H)-34\) are sums of distinct proper divisors of \(H\), where \(s(H)=\sigma(H)-H\). For the base \(M\), the 17 smallest divisors total 1033. Their subset sums contain \([34,999]\), and each further proper divisor is at most one plus the width of the accumulated interval.

To lift along \(p=17\) or 19, write \(H=p^a u\) with \(p\nmid u\). The proper divisors of \(pH\) consist of the old proper divisors, \(H\) itself, and the row \(p^{a+1}d\) for proper divisors \(d\) of \(u\). For each such \(d\), the difference between \(d\) and the sum of the strictly smaller divisors of \(u\) is at most \(u/32\). This is immediate if \(d\le u/32\). Otherwise \(t=u/d\) is an integer between 5 and 31. Every \(u/z\) with \(z\mid M\) and \(z>t\) is a strictly smaller divisor and the finite certificate verifies
\[
   1/t-\sum_{z\mid M,\ z>t}1/z\le1/32 .
\]
The previous interval has width plus one at least \(19H/32\), by monotonicity of \(I(H)=\sigma(H)/H\) and the base check. The new row can therefore be added in order without a gap. It adds \(p^{a+1}s(u)\ge17(I(M)-1)H>2H\), enough for the final coin \(H\). Induction gives the claimed interval on both unbounded axes. [Exact base, reciprocal comparisons and alternate high-prime check](smooth-input-infinite-cone.py) · [Replay](smooth-input-infinite-cone.txt)

**A mixed divisor bridges the core gap.** Suppose \(H\) is deficient and its proper sums contain \([C,s(H)-C]\). For a fresh prime \(q\) and a divisor \(m>1\) of \(H\), write \(z=qH/m\). If
\[
     2H-\sigma(H)+2C-1\le z\le s(H)-2C+1,
\]
then the four translates by \(0,z,H,H+z\) join into \([C,\sigma(H)+z-C]\) in the proper sums of every \(Hq^e\), \(e\ge1\). In fact \(H\) and \(z\) are distinct fresh coins, with \(z<H\), and both adjacent spacings \(z,H-z\) are at most the width plus one. At the first abundant exponent \(e\), one has \(0<E(Hq^e)=qE(Hq^{e-1})+\sigma(H)\le\sigma(H)\). The endpoint equality is allowed when the previous multiple is perfect and already semiperfect. If every smaller positive attainable excess below \(C\) already has a representation, all abundant members of the ray and their multiples are semiperfect.

In the second extremal box \(a,b\ge6\), the fixed block \(M\) is unitary and \(\gcd(M,\sigma(M))=455\), so every positive excess is at least 455. The lower corner \(H_0=M17^619^6\) has \((2H_0-\sigma(H_0))/H_0<13/10^9\), which bounds the normalized deficiency above throughout. Every admissible exterior prime \(q>31\) satisfies \(q<2/(2-v)<346307281\). Multiply prime factors of \(H\), retaining multiplicity, up to the first product \(m\ge2q\). This product exists since \(H\ge H_0>2q\) and is less than \(62q\). Thus \(H/62<z\le H/2\), and both displayed bridge inequalities hold. This excludes **every** odd weird extension on the entire box. The first extremal fixed core obeys the same argument with \(C=16\), \(\gcd(h,\sigma(h))=134995\), and \(q<471074538\). Since the third limiting index is \(3135367048405326359520/1567683530496858775429\), these first two exclusions give \(q\le249068130\) for every odd weird number with exactly one exterior prime.

## Full extension through input prime 47

Every odd abundant integer whose prime divisors are at most 47 is a sum of distinct proper divisors. Exactly 91438 divisibility-minimal abundant integers occur on this alphabet. The binary upper- and lower-index tree described above visited 379663 boxes. Of 91768 nondeficient lower corners, 61284 yield a represented ancestor above \(10^{21}\). All 98064 upper-index terminal boxes are nonabundant. The largest omission has 260 terms. A separate pass over the compressed table verifies the full prime factorization, positive excess, distinctness and properness of every omitted divisor, its exact sum, and deficiency after deleting each individual input prime for every root. The independent director tree tests coverage from the saved table.

```sh
python smooth-input-fast.py 47 /tmp/roots-47.txt
gzip -n -9 -c /tmp/roots-47.txt > /tmp/roots-47.txt.gz
cmp /tmp/roots-47.txt.gz smooth-input-47-certificates.txt.gz
python smooth-input-cover.py 47 smooth-input-47-certificates.txt.gz --only-witnesses
```

The uncompressed table has 20682614 bytes and SHA-256 `52a877517007bcb940cb30ffb7207690d78f1af72003aecb898762bb525f704f`. The compressed table has 8610082 bytes and SHA-256 `6f54aa136763e72832e2b8621d393b2e3b7e3bd061c7f652a0c08eb0a86f2b8b`. [All 91438 certificates](smooth-input-47-certificates.txt.gz) · [Tree counts and largest root](smooth-input-47.txt) · [Independent witness replay](smooth-input-cover-47-witnesses.txt)
