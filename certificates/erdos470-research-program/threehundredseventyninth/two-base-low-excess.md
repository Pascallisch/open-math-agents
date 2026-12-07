# A two-prime completion at normalized deficiency three can be weird only at two singleton heights

Let \(A\) be an odd deficient integer and \(h\mid\gcd(A,\sigma(A))\). Put \(a=A/h,\ S=\sigma(A)/h,\ s=S-a,\ d=2a-S\). Assume \(s\ge4\) and that every multiple \(hj\), \(0\le j\le s\), is a sum of distinct proper divisors of \(A\). For coprime fresh odd primes \(p<q\) and positive heights \(u,v\), let \(V=p^u q^v,\ N=AV\), and write \(e=(\sigma(N)-2N)/h\).

**Theorem.** At \(d=3\), if \(N\) is weird, then \(u=v=1,\ e=a-1,\ a\equiv7,11\bmod12\), and
\[
 a(2p+2q+1)=3pq+3p+3q+2.
\]
In particular every abundant completion of this type is semiperfect if either prime is repeated, if \(h\equiv1\bmod4\) (including every square \(h\)), or if \(3\mid a\). There is no height, size or internal-rank bound on the core. The remaining equation describes an arithmetic prerequisite. Whether the actual core and its physical divisor sums admit a weird number remains open.

**Entry to the low window.** If the smaller fresh prime satisfies \(p\le s+1\), the proper digit set \([0,s]\) folds over the successive \(p\)-powers with no gaps. More explicitly, if a deficient prefix has a complete normalized lattice, one step with the same prime can be treated using all rows of the *original* \(A\): the digits \(0,\ldots,s\) at \(1,p,\ldots,p^u\) form an interval as \(p\le s+1\), and the whole old-core coins \(a p^i\) for \(i<u\) fit since \(sp\ge a\). This gives the full normalized proper interval of \(Ap^u\). If \(Ap^u\) is perfect or abundant it is semiperfect by the [one-prime theorem](../threehundredfiftyfifth/normalized-terminal-lattice.md); otherwise use that theorem from the deficient complete prefix to add \(q^v\). A semiperfect divisor makes its multiples semiperfect by scaling.

For \(s+1<p<q\), the [three-row theorem and proper center](../nonexistence/ultra-20261206/proper-center-extension.md) treat every \(e\ge q\). R378 gives \(a\ge11,\ p\ge a+2,\ S\ge p,\ q<S<2p\). At smaller excess the unscaled target must be \(e=a-2\) or \(a-1\). Both are impossible for \(3\mid a\) by the [corrected original congruence](../threehundredseventyeighth/corrected-signs.md).

**Bounds on both heights.** Abundance implies \(K=Spq-2a(p-1)(q-1)>0\), which is odd here. Exact multiplicativity gives
\[
 K=\frac{Sp}{q^v}+\frac{Sq}{p^u}+
 \frac{e(p-1)(q-1)-S}{p^u q^v}.
\]
If \(u,v\ge3\), the right side is less than \(6/p+1/p^3<1\). One height is therefore at most two. For either prime \(z\) with height \(b\), and other block \(w^j\), the positive integer
\[
 J_z=\frac{S\sigma(w^j)+e(z-1)}{z^b}
     =S\sigma(w^j)z-2a w^j(z-1)
\]
is at least one. If \(j\le2\), \(w<2z,\ S<2z,\ e<z\) put the numerator below \(8z^3+5z^2+2z<z^4\) for \(z\ge13\). Thus both heights are at most three. If \(j=1\), the numerator is below \(2z(2z+1)+z^2<z^3\), ruling out a cube with a singleton.

**Odd low gap.** At \(e=a-2\) the odd integers \(N,A\) both have odd divisor sum, so both are squares. This forces \(u=v=2\). Reducing \(S\sigma(V)=2aV+a-2\) modulo 3 gives \(2a\sigma(V)\equiv1\), because \(V\equiv1\). Both primes must be 2 modulo 3. Thus \(3\mid K=2a(p+q-1)-3pq\); the displayed expression for \(K\) gives \(K<2+4+1=7\). Its oddness forces \(K=3\).

Write \(P=p+q,\ H=pq,\ L=P-1,\ T=\sigma(V)-V=HL+L^2+3L+3\). The equations \(2aL=3(H+1)\) and \(a(2T-1)=3(H^2+T)-2\), together with \(4H=P^2-(q-p)^2\), imply
\[
 (24P-9)(q-p)^2=15P^2+40P+20.
\]
Hence \(8P-3\) divides 2375, by multiplying the right side by 64 and reducing at \(8P\equiv3\). Among the divisors of \(2375=5^3\cdot19\), only 5 and 125 are 5 modulo 8. These give \(P=1,16\), incompatible with \(p\ge13\). This handles every normalizer \(h\). [Exact arithmetic replay](low-controls.py) · [Lean arithmetic lemma](../synthesis/TwoEscapeOddGap.lean)

**Even gap, cube and square.** If neither prime is singleton, parity eliminates two squares and the first height bound eliminates two cubes. The remaining shape is \(V=x^3y^2\). Set \(J=J_x\) in the height identity above. Then \(1\le J\le7\), since \(S(y^2+y+1)+e(x-1)<8a^3+6a^2+2a<(8)(a+2)^3\). Likewise \(K\in\{1,3,5\}\) by the bounds \(p\le S<2p,\ q<2p,\ e=a-1\) and both heights at least two. The cube gives \(4\mid\sigma(V)\), so \(a\equiv3\bmod4\) at this gap. Enumerate the odd residues of \(a,x,y\) modulo 8 with this constraint, imposing the definitions of \(K,J\) and the original equality. This leaves \((K,J)=(1,7),(3,1),(5,3)\). The same check modulo 3 on units leaves only \((3,1)\) in their intersection. Modulo \(y\) we now have
\[
 3=2a(x-1),\quad 1=(2a-3)x,\quad
 (2a-3)(x^3+x^2+x+1)=a-1 .
\]
Elimination gives \(3x^2-5x-1=0\) and \(2(x^3+x^2+x+1)=x+1\) modulo \(y\). Thus \((x+1)(2x^2+1)=0\). At \(x=-1\) the first polynomial equals 7; otherwise \(2x^2=-1\), and twice the first polynomial then forces \(5(2x+1)=0\). Squaring \(2x=-1\) contradicts \(4x^2=-2\) since \(y\ge13\). The scout's alternative integer Bézout identity is also checked in the replay. [Modular replay](cube-modular.py)

The director obtained a separate exact elimination using a bounded quadratic expression and resultants. It supplies 833 integer values covering each of two possible leading coefficients, independent of the size of the primes. [Second derivation](cube-auxiliary.md) · [Exact eliminant program](cube-curves.py)

**Even gap, singleton and square.** Let \(V=r^2 t\), with \(t\) the singleton in either position. At \(e=a-1\), \(J=J_r\) is a positive even integer. Since \(r\ge a+2,\ t<2a\),
\[
 J r^2=S(t+1)+(a-1)(r-1)< 2a(2a+1)+ar<5r^2 .
\]
The two remaining equations are
\[
 2a(r+t)=3r(t+1)+J,\qquad
 a(2t+r+1)=Jr^2+3t+r+2 .
\]
Eliminate \(a\) and cancel \(r-1\). At \(J=2\) this gives \(6t^2-rt-4r^2=3r+2\), impossible modulo 3 since \(rt\) is a unit. At \(J=4\) it gives
\[
 6t^2-5rt-8r^2=4t+7r+4.
\]
Put \(X=217r+104,\ Y=12t-5r-4\). The quadratic has one positive and one negative root in \(t\), so \(Y>0\) at the positive root. Its norm equation is \(X^2-217Y^2=-13488\).

Use the positive norm-one unit \(\epsilon=3844063+260952\sqrt{217}\). Multiply \(X+Y\sqrt{217}>0\) by an integer power of this unit to place it in \([\sqrt{13488/\epsilon},\sqrt{13488\epsilon}]\). The new integer coefficient of \(\sqrt{217}\) is positive and bounded by
\[
 \sqrt{13488(2\cdot3844063+2)/(4\cdot217)}<10931 .
\]
Direct perfect-square testing for \(1\le Y\le10930\) gives seeds \((\pm20,8),(\pm113,11),(\pm2708,184),(\pm5405,367),(\pm7615,517),(\pm86603,5879)\). Multiplication by the unit on \((X\bmod2604,Y\bmod12)\) sends the two coordinates to \(559X,7Y\); squaring gives the identity. Of the 24 seed/parity rows, six give \(X\equiv104\bmod217\), and their \(Y+5r+4\bmod12\) values are \(4,10,8,8,2,4\). None is zero. This excludes the last mixed-height shape. No classification of fundamental units is required. [Independent conic and orbit replay](singleton-conics.py) · [Full receipt](singleton-conics.out)

**Remaining two singletons.** Both odd exponents force \(4\mid\sigma(V)\), so \(a-1=e\equiv2\bmod4\) and \(a\equiv3\bmod4\). Since \(3\nmid a\), the two possible classes are 7 and 11 modulo 12. Also \(A=ha\) is an odd square, so \(h\equiv a\bmod4\). Substituting \(V=pq\) gives the claimed equation, equivalently \((3p-S)(3q-S)=S^2+3(a-2)\). For \(a\equiv7\bmod12\) both primes are 1 modulo 3; for \(a\equiv11\bmod12\) the primes are opposite modulo 3, by the same exact equation modulo 3. Formal parameters \(a=35,p=43,q=47\) pass. The equation alone supplies no core \(A\). For this specific profile a [physical divisor repair](singleton-repairs.md) represents the actual excess for every realizing core. Other formal profiles survive these repairs.

The director derived the low height bounds, the odd-gap elimination, the bounded auxiliary proof in the cube case and the two singleton-square conics. Team Nonexistence independently checked the bounds and odd-gap proof. The literature scout independently derived the odd-gap and square-normalizer arguments, supplied the shorter cube congruences and Bézout identity, and independently derived the conics. Team Existence ruled out the \(J=4\) conic by norm reduction. The director independently reproduced its reduction, all reduced seeds and projected residues. R355, R356 with its R378 erratum, and R378's high-excess theorem retain their separate credits. Dot's external review of this new low-excess theorem is pending.
