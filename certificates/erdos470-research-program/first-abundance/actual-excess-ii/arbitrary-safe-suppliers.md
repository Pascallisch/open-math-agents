# A unit representation or a compulsory cofactor at an arbitrary safe-prime supplier

Nonexistence II, 7 December 2026. Write \(N=Kpuz\) with deficient odd unitary square core \(K\) and distinct exterior primes \(p<u<z\). Put \(D=2K-\sigma(K)>0\), assume \(D\mid K\), and put \(A=K/D,\ S=2A-1\). Thus \(\sigma(K)=DS\). Work at the negative-skew first variance with \(j=1\). In Nonexistence I's notation,
\[
\begin{aligned}
 a&=u-p>0, &t&=2-3v>0,&u&=6A-3+2v,&z&=u+a+2t,\\
 18A&=6(a+t)^2+2t^2-3t-5,&C&=v+v(v-1)(5-8v)>0,&E&=\sigma(N)-2N=D(S+C).
\end{aligned}
\]
Here \(v<0\). For an odd prime \(q>5\) with \(225q\mid D\) and \((A,15q)=1\), define
\[
 L=a+3-2v+75qC,\qquad J={pD\over75q}-DC={D\over75q}(6A-L).
\]
A representation of \(J\) by distinct divisors of \(K\) produces \(E\) at this same integer. Omit the representing divisors from the full unit row of sum \(DS\) and add the singleton divisor \(pD/(75q)\). Every divisor used is proper in \(N\). The argument below uses individual divisors without requiring a complete normalized unit row. [First-variance identities](../../nonexistence/nonexistence-i-20261207/first-width-actual-excess.md) · [Complementary unit target](common-gap-target.md)

## A fixed interval at every prime height through 151

Write \(U(n)\) for all full-divisor subset sums, including zero. For every prime \(7\le\ell\le151\), every integer \(k\ge1\), and \(B=\ell^k\),
\[
                         [15B,22B]\cap\mathbb Z\ \subseteq\ U(225B).                 \tag{1}
\]
Here is a finite recurrence proof. The nine divisors of 225 are \(1,3,5,9,15,25,45,75,225\). Their subset sums form a set \(V\) of size 326. For each of the 33 indicated primes every residue modulo \(\ell\) occurs in \(V\). Take \(c\) to be the maximum of its least nonnegative representatives from \(V\), and \([l,r]\) the maximal consecutive run in \(V+\ell V\) containing \(18\ell\). The exact nine-coin and two-level enumerations give
\[
 \max_{\ell}{l+c/(\ell-1)\over\ell}={165461\over11772}<15
 \quad(\ell=109),\qquad
 \min_{\ell}{r\over\ell}={3060\over139}>22
 \quad(\ell=139).
\]
These extrema are reproduced by nine binary additions, the sum of two literal digit rows, and 33 prime tests in the attached verifier. Any interval \([h,H]\subseteq U(225\ell^i)\) yields \([\ell h+c,\ell H]\subseteq U(225\ell^{i+1})\) by taking the least matching low residue in \(V\). Iteration bounds the lower endpoint divided by \(B\) by \((l+c/(\ell-1))/\ell\), while the normalized upper endpoint stays \(r/\ell\). This gives (1). At 157, \(V\) misses exactly the residues 22 and 67, so \(15\cdot157^k+22\) is absent from the raw bank for every \(k\ge1\). Its low digit must belong to \(V\bmod157\). Other groups can still contribute. The [physical exclusion](physical-225-sieve.md) rules out \(7\mid K\) in this stratum.

## The full height of a physical unit block

Let \(7\le\ell\le151, \ell\ne q\) be prime, let \(\ell^k\parallel K\) with \(k\ge1\), and put \(s=v_\ell(A),\ b=k-s,\ A_0=A/\ell^s,\ B=\ell^k\). The following sufficient conditions give a representation of the exact \(E\):
\[
                    0<L\le A/6,\qquad B\ge4(q+1),\qquad
                         A_0\le7(q+1)B+1.                                     \tag{2}
\]
In units \(d=D/(225q\ell^b)\), the target \(J/d\) is the integer
\[
                          W=18A_0B-3L\ell^b .
\]
We have \(K/d=225q A_0 B\). Three legitimate groups of unit coefficients are the divisors of \(225B\), their \(q\)-multiples and their \(A_0\)-multiples. If \(A_0>1\) they are disjoint because \((A_0,225q\ell)=1\), \(q\nmid225B\). The error \(3L\ell^b\le A_0 B/2\). If \(A_0=1\), \(W\in[15B,22B]\) and (1) alone suffices.

If \(1<A_0\le7B+1\), choose \(X\in[15B,22B]\) least with \(X\equiv W\pmod{A_0}\). Then \(X\le15B+A_0-1\), while \(A_0\ge7\) since \(A_0>1\) is odd and coprime to 15. Thus \(Y=(W-X)/A_0\le18B\) and \(Y\ge(35/2)B-15B/7-1\ge15B\). Represent \(X,Y\) in the first and third groups using (1).

If \(A_0>7B+1\), the first two groups have a consecutive sum interval \([15(q+1)B,22(q+1)B]\), because the first interval has \(7B+1\ge q\) values. Its \(7(q+1)B+1\) integers cover all residues modulo \(A_0\) by (2). Choose its least \(X\equiv W\pmod{A_0}\). Now
\[
               {X\over A_0}< {15(q+1)\over7}+1\le {15B\over28}+1.
\]
Again \(15B\le Y=(W-X)/A_0\le18B\), so the separate \(A_0\)-group supplies the remainder. This verifies every literal divisibility even when all the height of \(\ell\) is in \(A\), i.e. \(b=0\).

## A growing cutoff on an individual prime of the coprime cofactor

There is a stronger conclusion giving an individual prime of \(A_0\). Retain \(0<L\le A/6\) and \(B\ge4(q+1)\). List the full prime-power blocks \(r_i^{h_i}\parallel A_0\) in increasing base order and write \(P_i=\prod_{j<i}r_j^{h_j}\). If
\[
                   r_i\le7B(q+1)\sigma(P_i)+1
                   \qquad\text{at every index }i,                              \tag{5}
\]
then the exact \(E\) is represented. The number of blocks and their heights are unrestricted. Thus a miss forces a prime strictly beyond this moving cutoff. It also forces such a violation for every other ordering of the blocks.

For a product \(P\) of preceding full blocks we select weights from
\(\{d,qd:d\mid P\}\), always including every \(d\mid P\). For each selected weight \(w\), the separate physical group \(w\operatorname{Div}(225B)\) gives every coefficient in \([15B,22B]\) multiplied by \(w\). These groups are disjoint since \((P,225qB)=1\) and \(q\nmid225B\). Write \(T(P)\) for the sum of the weights. We construct them so that digits from 0 through \(7B\) multiplying each weight cover every integer from 0 through \(7B T(P)\). Consequently the actual translated interval is
\[
                              [15B T(P),22B T(P)] .
\]
At \(P=1\) choose the weight 1. Suppose that the next block is \(r^h\). If \(r\le7B\sigma(P)+1\), place the old selection at each multiplier \(1,r,\ldots,r^h\). For consecutive levels the preceding digit interval has at least \(r\) values. Specifically its width is at least \(r-1\), and through level \(j-1\) the width is at least \(r^j-1\). The shifted intervals overlap or touch. Here \(T(Pr^h)=\sigma(r^h)T(P)\).

If \(7B\sigma(P)+1<r\le7B(q+1)\sigma(P)+1\), use *all* weights \(d,qd\) at levels \(1,r,\ldots,r^{h-1}\), and retain the old selection only at the top level \(r^h\). Adding each missing \(qd\) to the old low block preserves its consecutive digit interval, since \(qd\le qP\le7BT(P)+1\). This completes the low block up to \(7B(q+1)\sigma(P)\), at least \(r-1\). The same shifted-interval argument now gives the claim through \(r^h\), with
\[
            T(Pr^h)=(q+1)\sigma(P)\sigma(r^{h-1})+r^h T(P).
\]
Even after several such enlargements the available exponents of \(q\) in the weights are only zero and one.

Set \(\epsilon(P)=T(P)/\sigma(P)-1\). The ordinary step preserves \(\epsilon\). The enlargement increases it by at most \(q\,\sigma(r^{h-1})/\sigma(r^h)<q/r\). Since \(A_0\) is odd and coprime to 15, each \(r_i\ge7\). At an enlargement \(r_i>7B\sigma(P_i)\), so
\[
         \epsilon(A_0)\le{q\over7B}\sum_{j\ge0}7^{-j}
                    ={q\over6B}\le {1\over24}.
\]
The actual deficiency of \(K\) now matters. Since \(225A_0\mid K\) and \((225,A_0)=1\),
\[
         {\sigma(A_0)\over A_0}<{2\over I(225)}={450\over403},
   \qquad {T(A_0)\over A_0}<{450\over403}{25\over24}
                    ={1875\over1612}<{7\over6}.
\]
It follows that \(15B T(A_0)<(35/2)BA_0\le W\le18BA_0\le22B T(A_0)\). Every selected coefficient is an actual divisor of \(K/d\), where \(d=D/(225q\ell^b)\). Thus the translated interval supplies the required \(J\). This proof accounts for the cost of using a positive bank coefficient at every selected weight. Actual deficiency is used for that cost bound. The additive proof of (2) also works for nominal cores without it.

## A bound for every safe-prime supplier

Suppose \(3^2\parallel K,\ 5^2\parallel K, 225q\mid D, q\mid a,t\), and \(q=2m+1\ge11\) with \(q,m\) odd primes. We retain \(0<L\le A/6\). The equation for \(18A\) gives
\[
                   18A\equiv-5,\qquad 9S\equiv-14\pmod q,
\]
so \(q\nmid AS\). The exact 3,5 heights and \(225\mid D\) give \((A,15)=1\). Each supplier \(\ell^k\parallel K\) of \(q\mid\sigma(K)\) has even \(k\). Necessarily \(\ell\ne q\). If \(\ell\equiv1\bmod q\) then \(q\mid k+1\). In the other case its order modulo \(q\) is \(m\mid k+1\). The 3,5 blocks supply only 13 and 31, and neither is one of these safe primes. The index exclusion gives \(7\nmid K\). Thus every supplier satisfies
\[
                            \ell\ge11,\qquad B=\ell^k\ge11^{m-1}>4(q+1).
\]
For an actual miss, every supplier through 151 must therefore have an individual prime \(r_i\mid A_0\) with \(r_i>7(q+1)B\sigma(P_i)+1\) by (5). In particular \(A\ge P_i r_i>7(q+1)B P_i\sigma(P_i)\). This addresses a prime of the *coprime* part of \(A\) even when \(\ell\mid A\).

If \(N\) is strictly primitive abundant and misses \(E\), then irrespective of supplier bases, heights or rank,
\[
                          {\sigma(N)\over E}>157^{m-1}.                         \tag{3}
\]
For any full block \(\ell^k\parallel K\) strict deficiency of \(N/\ell\) gives \(E<\sigma(N/\ell^k)\), hence \(\sigma(N)/E>\sigma(\ell^k)>B\). This is the established primitive deletion bound. Any supplier above 151 therefore yields (3). If a supplier is at most 151 then \(A>7(q+1)B\). Here \(p=6A-L+75qC>5A\) and \(e=S+C<3A\), so \(\sigma(N)/E=1+2A puz/e>A^3>\ell^{3(m-1)}>157^{m-1}\). At \(q=1000000007\), both 157 and 163 have \(m\)th power \(-1\bmod q\) and so cannot supply \(q\). The same proof yields \(\sigma(N)/E>167^{m-1}\), with \(167^m\equiv1\bmod q\). The bound assumes the finite small-excess inequality \(L\le A/6\). For example, fixing \(q\) and \(v\) and increasing compatible \(a\) gives \(L/A\to0\). It does not cover all growing-\(q\) skews. [Earlier deletion and supplier-order argument of Nonexistence I and the director](../../nonexistence/nonexistence-i-20261207/square-output-capacity.md)

## A compulsory input cofactor for arbitrary supplier bases

Under the same 3,5 and safe-prime hypotheses, consider *all* inputs supplying \(q\). Let \(O\) index the bases of order \(m\bmod q\) and \(H\) the bases congruent to one. Define
\[
 F=\prod_{\ell\in O}\Phi_m(\ell)\prod_{\ell\in H}\Phi_q(\ell),\quad
 d_q=v_q(D),\quad F'={F\over q^{v_q(F)}m^{v_m(F)}},\quad
 G={F'\over\gcd(F',S)}.
\]
The product divides \(DS=\sigma(K)\) because each cyclotomic factor divides the output of its own full block. Thus \(G\mid D\mid K\). Furthermore
\[
   G>\frac{\prod_{\ell\in O}\ell^{m-1}\prod_{\ell\in H}\ell^{q-1}}
                 {m^{|O|}\,q^{d_q}\,S}.                                       \tag{4}
\]
Indeed \(v_q(F)\le d_q\) since \(q\nmid S\). For odd prime \(n\), a prime \(r\mid\Phi_n(\ell)\) either has order \(n\) for \(\ell\bmod r\), or \(r=n,\ \ell\equiv1\bmod n\) and \(v_n(\Phi_n(\ell))=1\) by the lifting-the-exponent identity. In particular \(v_m(F)\le|O|\). Finally \(\Phi_n(\ell)>\ell^{n-1}\) and the entire removed factor from \(S\) is at most \(S\). Every prime of \(G\) is \(1\bmod(q-1)\) or \(1\bmod 2q\) and is at least \(2q-1\), since the first candidate \(q\) from the first class was removed. Whenever the right side of (4) is at least one, a further input with those exact restrictions is compulsory. At a single supplier the factor from its own cyclotomic output is coprime to that supplier. With several suppliers a prime can occur in another block. If \((G,A)=1\), squareness gives \(G\operatorname{sf}(G)\mid D\), where \(\operatorname{sf}(G)\) is the product of primes of odd valuation. This cofactor conclusion uses neither strict primitivity nor (2).

Oddness gives even heights in the square core, restricts the possible orders at \(q\), and, with coprimality to 15, gives \(A_0\ge7\) when \(A_0>1\). At \(70=2\cdot5\cdot7\) the required square core with \(225q\mid D\) cannot divide 70. Its excess 4 is missed and its proper divisors up to 4 are 1 and 2.

## Controls at the same target

For \(q=107,m=53,\ell=11,k=52\), take
\[
    t=661q=70727,\quad v=-23575,\quad a=2076313229496450,\quad
    A=1437025542425226885964141050047 .
\]
Here \(C=104827451117425, L=843316608446879228, 403\mid S, (A,15q\ell)=1, L<A/6\). This passes both compulsory 13,31 congruences for the 11-supplier class. Also \(450\mid a, a+t\equiv0\bmod q^2, p\equiv154\bmod225, 3p+10\equiv0\bmod q\). With \(B=11^{52}\) the literal construction uses 61 unscaled unit coefficients and 95 \(A\)-scaled ones. The verifier reconstructs all 156 distinct coefficients, divides them into \(225qAB\), sums them to \(W\), and computes their digest \(\mathtt{3f534d2b695fa2f0e88d4003e9acbb70e69a23ed9dd048f62d9e942abcf0373a}\). At those exact polynomial data,
\[
          11^{52} < {S(p+1)(u+1)(z+1)\over S+C} <157^{52}.
\]
Thus an individual 11-block passes the older deletion test. The interval construction supplies the exact unit digit.

The nominal odd square \(K_0=225q^2 11^{52}A^2\) contains all the unit divisors after multiplication by \((K_0/A)/(225qB)\). Its actual deficiency exceeds the nominal \(K_0/A\). Every integer \(2\le d\le5000\) fails to divide \(A\) and \(A<5000^9\), so \(A\) has at most eight distinct prime factors. This bounds \(I(K_0)\) above by \((403/225)I(q^2)(11/10)(5000/4999)^8<1.993<2-1/A\). In addition \(4657\mid u\) and \(131\mid z\). The numerical witness certifies the arithmetic and literal coin representation. A qualifying core and exterior primes would additionally be needed to exhibit an actual first-abundance integer.

For the same supplier data,
\[
        G=\Phi_{53}(11)/107=14602544409614436100034869734875413442877124017944219 .
\]
Here \(v_{107}(\Phi_{53}(11))=1,\ v_{53}(\Phi_{53}(11))=0\), and \(G\) is coprime to \(AS\). Hence this specific cofactor is compulsory in any true completion containing the 11 block, regardless of other suppliers. It is \(1\bmod106\) and \(3\bmod4\), so some prime of odd valuation at least 213 acquires another copy in \(D\). For an additional negative control on the additive method, the 157 one-digit residue omission above only prevents this recurrence, whereas the frozen \(t=1561\cdot1000000007\) exclusion is physical at every \(a\) by the [13/31 sieve](physical-225-sieve.md).

For a control exercising two successive enlargements in (5), use \(B=31^2,\ q=23,\ A_0=6733\cdot45299621^2\). Both displayed bases are prime. The second has repeated height, and both exceed the raw cutoffs \(6728,\ 45299619\) respectively. Each passes the \(q\)-enlarged cutoff. The weight construction gives \(T(A_0)=13865747434302491389\) at \(A_0=13816490777252934853\). The verifier reconstructs \(18A_0B-3B\) from 65 distinct divisors of \(225qB A_0\). The nominal square \(225q^2B A_0^2\) is deficient, with index below 1.94. This checks the physical weights of the general interval calculation. The repeated-height example does not impose the exterior variance equation or claim that \(31^2\) supplies 23.

The general safe-prime order and primitive deletion facts belong to earlier project work. The complementary unit target, interval lift, full-height normalization, moving prime cutoff and cofactor inequality here are the Nonexistence II calculation. Thing 2's [signed square-tail review](../../actual-excess-directive/evidence/thing2-83abe8922e1d-thing2-20261207T084500Z-ae-t7-square-spread-audit.md) concerns Nonexistence I's separate prime reduced-denominator hypothesis. The unresolved small-excess branch permits a large ratio \(\sigma(N)/E\) and prime factors beyond the moving cutoff. Other small-core heights also remain open. [Exact verifier](arbitrary-safe-suppliers.py) · [Output](arbitrary-safe-suppliers.out)
