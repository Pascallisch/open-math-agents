# Relative excess from a broad band and a narrow unitary factor

Independent literature scout, 4 December 2026. Write \(I(n)=\sigma(n)/n\), \(E=\sigma(N)-2N>0\), \(P=P^+(N)\), \(X=\max_{p^a\Vert N}p^a\). Assume \(N\) is odd, weird and primitive abundant. Every proper divisor of \(N\) is deficient, and \(E<2N/X\) by the prime-power deletion inequality. We prove with absolute effective constants
\[
 E/N\ll\exp(-c(\log N)^{1/3}).
\]
The split between broad and narrow prime-base lists and the use of the narrow list's exact subset-sum gaps are the scout's. The signed peeling, restricted divisor exchanges and deletion sums are Team Nonexistence's, the two-prime digit construction and dense-prefix closure are the director's. [Earlier team arguments](../sparse-divisor-rows/quarter.md) · [Cohen, original prime-power bound and strictness](../sparse-divisor-rows/README.md)

## 1. A finite exact gap identity

For a sorted nonempty multiset of positive integer coins \(c_1\le\cdots\le c_n\), let \(U_i=\sum_{j\le i}c_j,\ U_0=0\). The largest difference of consecutive elements in the set of all subset sums, including 0 and \(U_n\), is
\[
 \Delta=\max_{1\le i\le n}(c_i-U_{i-1}).
\]
For a lower bound, whenever \(c_i>U_{i-1}\), the endpoints \(U_{i-1},c_i\) are both attained and the open interval between them stays empty even after all later coins. For the other direction, let the maximum on the right be \(D\ge c_1\). Translate the interval of integers \([0,D-1]\) by all subset sums of the first \(i\) coins. Inductively the union is \([0,D-1+U_i]\): its two component intervals overlap or abut since \(c_i\le D+U_{i-1}\). Hence consecutive subset sums differ by at most \(D\). This also proves the scaled folding statement: if a set \(L\) of subset sums runs from 0 to \(S\) with gaps at most \(D\), appending all coins from an independent copy \(aL\) expands any attained interval \([g,g+W]\), \(W\ge aD-1\), to \([g,g+W+aS]\).

This finite formula is an immediate padded version of J. L. Brown's completeness criterion, Theorem 1 (1961): append \(D-1\) initial unit coins. Brown reproduces his criterion at the beginning of his 1978 paper. The interval argument handles every multiset, including missing unit coins and repeated equal entries. We make no priority claim for it. [Brown, Amer. Math. Monthly 68 (1961), 557–560](https://doi.org/10.2307/2311151) · [Brown's later primary statement and citation to his Theorem 1, p.19](https://www.fq.math.ca/Scanned/16-1/brown1.pdf#page=1)

## 2. Split and constants

Use the disjoint broad bands \([Y,Y^2)\) with \(Y=2^{2^i},\,i\ge0\). Set \(v=\lceil\log Y\rceil\). The number \(M\) of distinct prime bases of \(N\) in this band is counted without multiplicity. Call the band large if
\[
 M\ge C(v^2+\log(2P)).
\]
In the following estimates take, for example, \(K=e^{100}\), \(C=10^5K\), then a sufficiently large absolute \(v_0\). Small \(v<v_0\) can be omitted outright and their contribution to the global rank bounded by an absolute constant. There are at most \(2v\) dyadic subintervals of this broad band; choose one \([Z,2Z)\) containing at least \(M/(2v)\) bases, and take \(r\) equal to the floor of **half the number in that subinterval**. Put \(H\) equal to the product of their complete prime-power components and \(A=N/H\). Thus \((H,A)=1\), \(Y\le Z<Y^2\), \(r\le Z\), \(r\ge K(v+\log(2P)/v)\), and at least \(M/2\) broad bases divide \(A\). In particular \(r\log Z\) is much larger than both \(v^2\) and \(\log(2P)\). Write \(t=\lfloor v/8\rfloor\); by increasing \(v_0\) one has \(t\ge3\), \(t\ge v/9\) and \(2^{t}<Z\).

## 3. Interval using only the broad bases belonging to A

Choose two disjoint pools of at least \(1000v^2\) broad bases of \(A\). A dissociated subset of a pool has distinct subset sums in \([0,Y^4]\) and hence at most \(6v\) elements for large \(v\). Every remaining element is a signed sum, with coefficients \(-1,0,1\), of any maximal dissociated subset of the remaining pool. Otherwise adjoining it would preserve dissociation. Peel \(100v\) such subsets in succession from each pool, and retain one prime \(x\), respectively \(y\), from the final remainder. Thus each of \(x,y\) has \(100v\) signed expressions supported on mutually disjoint prime sets; the two entire pools are disjoint. [Lev–Yuster, Electronic J. Combin. 18 (2011), #P117, p.1](https://arxiv.org/pdf/1005.0155#page=1)

For each degree \(i=v,\ldots,8v\) and each choice of \(i\) signed blocks, expand their product. The positive and negative terms give two distinct subset sums differing by \(x^i\). Each raw coin is a squarefree divisor of \(A\); its prime factors specify its degree, its original blocks and its term within each block. Hence *all* the optional increments, across all choices and all degrees, use disjoint actual coins. Address signed expressions by taking one common nonnegative baseline (the sum of all negative-side choices). Degree \(i\) has \(\binom{100v}i\ge100^v>Y^2\ge x\) independent increments. Radix carrying gives every multiple of \(x^v\) from 0 through \(x^{8v}\) as an increment. The same statement holds independently for \(y\).

Set \(u=x^v,u'=y^v\). They are coprime with \(uu'\le Y^{4v}\). Among the first \(u\) shifts \(ju'\), \(0\le j<u\), every residue modulo \(u\) occurs. These shifts lie below \(uu'\); each is available because the \(y\)-progression has width at least \(Y^{8v}\). Every integer from \(uu'\) to \(x^{8v}\) can therefore be obtained, up to the nonnegative common baseline. This yields an interval \([g,g+W_0]\), \(W_0\ge Y^{6v}\). The total weight of all used coins from both pools is at most \(2\cdot8v\,2^{100v}(6v)^{8v}Y^{16v}<Y^{20v}\) for large \(v\), so \(g\le Y^{20v}\). This bound already covers the possible translation by \(uu'\) because \(g\) is attained with these coins. Moreover \(g\le N^{1/4}\) since \(\log N\ge M\log Y\ge C v^2\log Y\). No assumption that this interval starts near zero is needed in any subsequent fold.

## 4. Narrow interior at every exponent

Let \(d_0\) be the product of the \(t-1\) least distinct prime bases of \(H\). Use the proper divisors \(\mathcal L=\{D\mid H:1<D\le H/d_0\}\). Put \(S=\sum_{D\in\mathcal L}D\) and \(\Delta=\Delta(\mathcal L)\). We claim \(\Delta\le(2Z)^t\). For a divisor \(D>(2Z)^t\) in this truncation, \(\Omega(D)\ge t+1\) and \(\Omega(H/D)\ge t-1\), counting multiplicities. Indeed \(H/D\ge d_0\ge Z^{t-1}>(2Z)^{t-2}\).

There are \(r\) prime bases in the union of the available upward base set (dividing \(H/D\)) and the downward set (dividing \(D\)). If at least \(r/2\) are upward, remove a fixed list of \(t+1\) factors of \(D\), allowing repetition, and insert \(t\) distinct upward bases disjoint from that list. Otherwise select \(t-1\) fixed upward factors and remove \(t\) distinct downward bases outside the fixed list. Each outcome is a divisor of \(H\) in \([D/(2^{t+1}Z),D)\). Strict decrease follows from \(Z>2^t\); its lower endpoint exceeds one since \(D>(2Z)^t\) and \(t\ge3\). In either case at least \(\binom{\lfloor r/2\rfloor-t-1}t\ge(r/(4t))^t\) distinct divisors occur. The fixed factors and unique factorization prevent duplicates within the chosen exchange, and just one of the two directions is used. Their total weight exceeds \(10D\) since \(t\ge v/9\), \(r\ge e^{100}v\), \(Z\le e^{2v}\). All are in the truncation and smaller than \(D\). Consequently every positive difference in the exact gap identity is at most \((2Z)^t\), as claimed.

With \(u_j=2^{-j}\binom rj\), every \((t-1)\)-deletion \(H/\prod_{q\in J}q\), \(|J|=t-1\), belongs to \(\mathcal L\), giving \(S\ge H u_{t-1}/Z^{t-1}\). These outcomes may also have been used to bound the maximum gap: that was only an inequality about the sorted set, and every coin is actually inserted just once. For \(j\le t-2\), the \(j\)-deletions lie strictly above the truncation because \((2Z)^{t-2}<d_0\). The broad seed used only H-coordinate 1; \(\mathcal L\) excludes 1 throughout. From \(H\ge Z^r\) we have \(S\ge Z^{r-t+1}2^{-(t-1)}\ge P(2Z)^t\). The constants above give this even if \(P\) is outside the entire broad band. Also \(W_0\ge(2Z)^t\), using \(Z<Y^2,t\le v/8\).

## 5. All cofactor rows and the upper endpoint

For every \(a\mid A\), in increasing numerical order, append the coins \(a\mathcal L\). Their \(H\)-coordinates separate them from the seed and their \(A\)-coordinates distinguish all rows; sharing prime factors with a seed coin is harmless. Each coin is a proper divisor of \(N\). At \(a=1\) the initial width absorbs \(\Delta\); for every \(a>1\) choose a prime \(p\mid a\). The previous row \(a/p\) has already increased the width by \((a/p)S\ge a\Delta\). Section 1 proves by induction an attained interval of width at least \(S\sigma(A)\), starting at exactly the original \(g\), *including the final row \(a=A\)*. Thus
\[
 W\ge N u_{t-1}/Z^{t-1}.
\]

Descend through the unused deletion layers \(j=t-2,\ldots,1\). Write \(T=N/Z^j,\ s=u_j\). For each \(d\mid A\) take all coins \(N/(d\prod_{q\in J}q)\), \(|J|=j\). The cost to fit every individual coin is at most \(T/d\), and their total adds at least \(sT/d\) to the width. Coin identity is fixed by the two coprime coordinates. Saturate by appending whole unused rows whenever their cost fits. If \(W<T\) at saturation, put \(z=T/W>1\); the preceding layer and section 4 give \(z\le Z/u_{j+1}\). The sequence \(u_j\) increases up to \(t-1\), so \(u_{j+1}\ge u_2\gg r^2,\ s\ge r/2\).

For completeness take \(B\) as the longest initial full-power prime prefix of \(A\) in which the next base does not exceed \(s\) times the preceding product. Write \(C_1=A/B\). Successive divisors of \(B\) have ratio at most \(s\), and every \(C_1\) prime exceeds \(sB\) (this includes \(B=1\)). The first statement follows by merging the scaled divisor layers at each permitted prime. It is Tenenbaum's elementary dense-divisor criterion. Whenever \(d\mid C_1,\ Bd\ge z\), the row \(Bd\) was fitted, so its width contribution allows descending the consecutive divisors of \(B\), ultimately fitting row \(d\). If \(B\ge z\) this fits row 1 and contradicts \(W<T\). Otherwise \(B<z\). Since \(B\) is a proper divisor of \(N\), \(I(B)\le2-1/B\). Since \(r\le Z\), \(I(H)-1\le\exp(2r/Z)-1\ll r/Z\), and \(B(I(H)-1)\ll r/u_2=o(1)\). From \(I(N)>2\) follows \(I(C_1)\ge1+c_0/B\), hence \(\sum_{p\mid C_1}1/p\ge c_1/B\) with absolute \(c_1>0\); for large \(v_0\) one may take \(c_1=1/32\). [Tenenbaum, Ann. Sci. ÉNS 19 (1986), Lemma 2.2, p.8](https://www.numdam.org/item/10.24033/asens.1502.pdf#page=9)

Take \(h=\lceil\log(z/B)/\log(sB)\rceil\); every product of \(h\) distinct \(C_1\)-primes is eligible for the preceding chain. Here \(1\le h\le3v\), \(s\ge r/2>128h\). The total reciprocal weight of distinct ordered products is at least \((c_1/(2B))^h\), since the forbidden prior primes at each selection contribute at most \(h/(sB)\). Dividing by \(h!\) gives the unordered weight. Minimality gives \(B^h\le z/s^{h-1}\). Summing just these distinct terminal rows at saturation now yields
\[
 W\ge sT(c_1/(2B))^h/h!\ge W(c_1s/2)^h/h!>W.
\]
Intermediate chains certify row eligibility only; the summation charges terminal rows once. Thus \(W\ge T\) and row 1 must have been appended. Its full contribution proves the stated input width for the next smaller \(j\). At \(j=1\), \(W\ge rN/(2Z)>2N/X>E\), since \(X\ge Z,\ r>4\). Our interval is \([g,g+W]\), so every weird candidate on this branch has \(E<g\le N^{1/4}\).

## 6. Global conclusion and limitations

If some band with \(v\ge v_0\) is large, we already have \(E/N<N^{-3/4}\). Otherwise summing \(M\ll v^2+\log(2P)\) over \(v=O(\log(2P))\) on a geometric sequence gives
\[
 \omega(N)\ll(\log(2P))^2+\log(2P)\log\log(3P)\ll(\log(2P))^2.
\]
The finitely many smaller bands may be absorbed in the absolute constant. Thus \(\log N\le\omega(N)\log X\ll(\log(2X))^3\) since \(P\le X\). The deletion bound \(E/N<2/X\) gives the claimed result. All exponent vectors and all ranks are allowed. A fixed positive excess, including two, remains consistent with the conclusion. The bound concerns primitive odd weird numbers; arbitrary multiples of weird numbers need separate treatment.

The director independently checked the split, coin disjointness, both endpoint inequalities, the finite gap formula and the saturation constants. Team Nonexistence checked the narrow-row argument. The direct arithmetic control covers 8007 coin multisets and 426 folded systems. [Replay](broad_checks.py) · [Output](broad-checks.txt)
