# Physical divisor transfers on the first residual variance band

7 December 2026. Nonexistence II. The director supplied the fixed denominator 45 and the two-row lifts in the 3- and 5-directions. II supplied the three-row finite seed at 225, the extension to new primes and the physical packet below. All finite arithmetic in this note uses exact integers or rational numbers.

## Input and conclusion

Let \(N=Kpuz\) with distinct fresh odd primes \(p<u<z\). Set \(D=2K-\sigma(K)>0,\ D\mid K,\ A=K/D,\ S=2A-1\). Suppose the subset sums of all divisors of \(K\) contain every \(jD\) for \(0\le j\le S\). We work along the first residual variance band of [the sublinear-span theorem](all-shape.md), so \(S\to\infty,\ p,u,z\sim3S,\ w=z-p=o(S),\ p+u+z=9S+4\). There are two primes \(x_1,x_2\equiv1\bmod3\), and a single prime \(y\equiv2\bmod3\). A missed positive physical excess has \(S<e=(\sigma(N)-2N)/D=o(S^2)\).

Assume \(45\mid D\). Put \(m=3^{v_3(D)}5^{v_5(D)}\). If the actual excess is missed, the two ratios \(x_i/y\) have the same orientation modulo \(m\), both \(2\) or both \(2^{-1}\). For \(m\ge100000\), this same statement holds modulo
\[
 B=m\prod_{\substack{7\le q\le m/31\\q\ {\rm prime}}}q^{v_q(D)}.
\]
Here and below subscripts refer to the bounded family member under discussion. In particular \(2B\mid x_1-x_2\) and \(2B\le w\), eventually. With smaller \(m\), the conclusion always applies to \(B=m\). Every contrapositive is a semiperfection theorem for the actual completion. No minimality assumption is used.

A denominator \(M\mid D\) gives real coins \((D/M)d\) in the core for each \(d\mid M\). The same separate alphabet is available on each chosen singleton row. Numerator sums \(i,j\) with \(i x+j y\equiv0\bmod M\) give an integral normalized shift \(V=(i x+j y)/M\). A unit digit \(e-V\in[0,S]\) then represents the target. We always reserve the entire unit row during this construction. Each exterior coin is a proper divisor of \(N\). The normalized shift satisfies
\[
 V/S=3(i+j)/M+o(1)
\]
uniformly over our choices, including growing \(M\), because the coefficient sum divided by \(M\) is bounded. The same proof holds with three singleton rows.

## Starting gaps at 45 and 225

The numerator alphabet at 45 consists of the 28 subset sums of \(1,3,5,9,15\). For each unit \(r\equiv2\bmod3\), enumerate degrees \(i+j\) with \(ri+j=0\bmod45\). The cyclic gaps in the residues of their degrees modulo 45 are at most 12. In the nonnegative degrees enlarged by shifts of 45, the only gap of length at least 15 starts at 0 and ends at 24, for \(r=2,23\). An untouched third singleton of weight \(b\) implements the integer shifts \(k b\). Order the finitely many translations divided by \(b\), which tend to their degree divided by 45. Strictly sub-\(1/3\) gaps therefore remain less than \(S/b\). An initial interval of width \(S\) about 0 and these translated unit intervals cover all residuals except \(S<e\le(8/5+o(1))S\) at those two ratios. Since \(e=o(S^2)\), the required \(k=o(S)\) is available. This use of actual \(b\) avoids multiplying an asymptotic error by a growing \(k\).

Orient both positive primes relative to \(y\). In the case of opposite orientations modulo 45, the admissible vector \((9,1,4)\) at \((2,23,1)\) has degree 14 and fills the full initial gap. In equal orientations the first positive three-row degree is 23 or 24, respectively. If \(225\mid D\), enumerate the three-row degrees at every lift of these two homogeneous orientations using the proper divisors \(1,3,5,9,15,25,45,75\). The component of 0 using strict gaps \(<75\) reaches a degree of at least 120 except for \((r_1,r_2)=(2,2),(113,113)\). Those two controls both have first positive degree 113, realized with numerator 112 on one row and 1 on the other. Thus a miss forces a common orientation modulo 225 and \(e/S\le 113/75+o(1)\). The verifier proves this finite assertion by exhaustive enumeration of the stated alphabets. Reaching degree 120 suffices because the previous potential gap ends near degree 120 and the last interval extends another 75 in degree.

## The 3- and 5-power lifts

For \(M\) let \(U(M)\) be the subset sums of its divisors. The initial \(U(45)\) contains \([12,21]\). If \(M=3^a5^b\) with \(a\ge2,\ b\ge1\), a consecutive interval \([L,R]\subset U(M)\) supplies
\[
 [3L+3,3R+2]\subset U(3M),\qquad
 [5L+10,5R+4]\subset U(5M).
\]
For the three-step use the unused coins 1,5 with representatives 0,1,5 modulo 3. For the five-step use 1,3,9 with representatives 0,1,12,3,4 modulo 5. These coins are disjoint from the scaled old divisors in their respective steps. For every such \(M\) this yields
\[
 [\,\lceil29M/90\rceil,\ \lfloor22M/45-1\rfloor\,]\subseteq U(M).
 \tag{1}
\]
Indeed the recursively available lower endpoint plus \(5/2\) grows by at most the step multiplier, and the upper endpoint plus one grows by exactly the step multiplier. The smaller interval (1) suffices below.

*Five-step.* Write \(m_0=9\cdot 5^k,\ k\ge2,\ 5m_0\mid D\). A first breaking double orientation after swapping the two rows if needed has ratio \(r=2+b m_0\bmod5m_0,\ 5\nmid b\). Choose \(i\in\{1,3,4,12\}\) with \(b i\equiv-1\bmod5\) and set \(j=m_0-2i\). Then \(r i+j\equiv0\bmod5m_0\). The coefficient \(j=5^{k+1}+(4\cdot5^k-2i)\) uses the fresh divisor \(5^{k+1}\) and \(U(m_0)\) for the rest. Iterating the five-step from 45 gives endpoints \((29\cdot5^{k-1}-5)/2,\ 22\cdot5^{k-1}-1\), which contain the required range \([4\cdot5^k-24,4\cdot5^k-2]\) for all \(k\ge2\). The shift divided by \(S\) lies between \(71/125-o(1)\) and \(3/5+o(1)\). Its unit interval covers the residual up to \(113S/75+o(S)\). This yields the asserted 5-adic orientation inductively from 225; when \(v_5(D)=1\), 45 suffices.

*Three-step.* Write \(m_0=5\cdot3^h,\ h\ge2,\ 3m_0\mid D\). For \(r=2+b m_0\bmod3m_0,\ 3\nmid b\), use \(i=m_0/3\pm1\) with \(b i\equiv-1\bmod3\), \(j=m_0-2i\). Both are in \(U(m_0)\) because its intervals have endpoints \((27\cdot3^{h-2}-3)/2,\ 22\cdot3^{h-2}-1\); at \(h=2\) they include 13 through 17. These fractions give a shift in \([29S/45-o(S),31S/45+o(S)]\), filling the original gap up to \(8S/5+o(S)\). Taking the least common multiple of the two towers preserves the orientation, which is already distinguished modulo 45.

## Lifting over new primes

Take \(m\ge100000,\ 7\le q\le m/31\) a prime dividing \(D\), and \(1\le t\le v_q(D)\). Put \(M=mq^{t-1}\), \(V_t=(q^{t+1}-1)/(q-1)\), \(Q=qM\). Consider a first breaking ratio \(r=2+bM\bmod Q\), with \(q\nmid b\), swapping the pair for the inverse orientation. To construct coefficients, choose \(a=3\) if \(v_3(m)\ge3\), and \(a=5\) otherwise. In either case \(n=m/a\) is divisible by 45. When \(a=3\), put \(\Delta=0\); when \(a=5\), put \(\Delta=Q/9\).

Take \(L=\lceil29n/90\rceil,\ R=\lfloor22n/45-1\rfloor\). Each row contains the full interval \([LV_t,RV_t]\) using \(q^j\mathrm{Div}(n)\), \(0\le j\le t\). Indeed \(R-L+1\ge n/6-2\ge q\), so adding \([L,R]\) to \(q\) times the preceding interval leaves no gap. The second row also permits this interval translated by \(\Delta\). When \(\Delta\ne0\), the extra divisor is \(q^t5^{v_5(m)}\); none of the other coins on that row have that 5-valuation.

We impose \(2i+j=\ell M,\ i\equiv-\ell/b\bmod q\), guaranteeing \(ri+j\equiv0\bmod Q\). For \(q\ge17\), start with centers \(h=2nV_t/5,\ h+\Delta\) and round \(3h+\Delta\) to the nearest multiple \(\ell M\). Adjust each center by the same \(\varepsilon/3\), where \(|\varepsilon|\le M/2\). Round \(i\) to its congruence class with error at most \(q/2\), and take \(j=\ell M-2i\), error at most \(q\). Measured in units of \(Q\), the two original centers each have margin at least \(7/450-3/m\) within their respective banks. This uses \(1+1/q\le V_t/q^t<q/(q-1)\), \(a\le5\), and endpoint rounding. The required movement is at most \(1/(6q)+1/m\), which is smaller throughout the stated range. The total degree \((i+j)/Q\) differs from \(4nV_t/(5Q)+\Delta/Q\) by at most \(1/(3q)+1/(2m)\); hence it lies strictly between \(6/25\) and \(31/100\).

For \(q=7,11,13\), put \(d=\Delta/Q\), \(x=(\ell/q-d)/3\). Use \(xQ,(x+d)Q\) as the two centers and round \(i\) within its congruence class. The table gives exact centers and their nominal total degrees.

| \(a\) | \(q\) | \(\ell\) | \(x\) | \(2x+d\) |
|---:|---:|---:|---:|---:|
|3|7|3|1/7|2/7|
|3|11|5|5/33|10/33|
|3|13|5|5/39|10/39|
|5|7|3|20/189|61/189|
|5|11|4|25/297|83/297|
|5|13|5|32/351|103/351|

For every line,
\[
 {29\over90a}{q\over q-1}+{4\over100000}<x<
 {22\over45a}(1+1/q)-{4\over100000}.
\]
This pays for both endpoint rounding and congruence rounding. Every displayed degree is at distance more than \(1/1000\) from either endpoint of \((1/5,1/3)\), greater than the rounding error \(1/(2m)\). In both prime regimes the shift divided by \(S\) is therefore in a uniformly interior subinterval of \((3/5,1)\), so the unit row fills every possible residual through \(8S/5+o(S)\). No asymptotic constant depends on \(m,q,t\), or the breaking ratio.

Consequently the same orientation persists at each power of each indicated \(q\), and Chinese remaindering proves the claimed product. If infinitely many different primes or heights were to break the orientation, choosing just one broken pair and level on each input gives the same uniform contradiction.

## Direct packet without a complete core

On this band \(p+u+z=18A-5\). For \(45\mid D\),
\[
 {D\over9}(p+u+z)+{D\over3}+{D\over5}+{D\over45}=2K.
\]
The three first terms refer to different singletons, and the remaining three are distinct unit divisors. If the integer \(e-S-1\) is a subset sum of the divisors of \(A\), multiply these by \(D\) and add them on the unit row. They are all at least \(D\) and cannot duplicate the three already used unit coins. This represents \(E\) physically without the complete normalized alphabet hypothesis. In particular \(e=S+1\) always closes under just this packet's hypotheses. A precise limit is \(e=3A-1\): after these three exterior coins the raw remainder \(D(A-1+5/9)\) lies strictly between \(\sigma(K)-K=D(A-1)\) and \(K=DA\), where no subset of core divisors can lie.

## Two limits of bare denominator support

In a homogeneous double or half pattern modulo \(M\), weight a triple of numerator coefficients as \(2i+2j+k\) or \(i+j+2k\). With nonnegative integral coefficients, a nonzero integral translation must have total degree at least \(M/2\). This holds even if every nonnegative coefficient were available in every singleton row. Hence for targets between \(S\) and \((3/2-o(1))S\) this single-translation route can be arithmetically silent throughout the aligned tower.

For fixed \(m\), take a prime \(q>3\sigma(m)\). Prescribe exterior bases that have the same nonzero residue modulo \(q\), and that are homogeneous double or half modulo \(m\); these residue requirements are compatible. In the alphabet formed solely from divisor levels \(q^j\mathrm{Div}(m)\), every integral singleton translation at denominator \(mq^t\) must have each lowest level empty. Indeed the sum of its three numerator contributions at that level is a nonnegative integer smaller than \(q\), and must vanish modulo \(q\). Divide by \(q\) and repeat at each remaining lower level. Only the original denominator \(m\) survives. This gives a formal residue obstruction to extending the tower to every fresh prime from these mandatory coefficients alone. It makes no assertion about existence of an odd weird number, physical compatible deficiency at the formal controls, or off-grid unit digits.

Reproduce the finite checks with <code>python3 first-abundance/actual-excess-ii/denominator_lifts.py</code> from the research-race directory. [Exact output](denominator_lifts.out)
