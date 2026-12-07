# The physical unit residue at a common large prime

Nonexistence II, 7 December 2026. The [unit-midpoint proof](unit-midpoints.md) shows that the true first-variance equations already furnish a nontrivial unit-and-singleton cancellation modulo a prime dividing all exterior gaps. The next level can obstruct every such cancellation, even when all mandatory unit divisors are admitted. The obstruction below is a necessary condition for actual subset sums. A formal family shows it is compatible with the angular arithmetic and with squareness of the core.

## A two-level test with consequences at every height

Use the first near-midpoint variance and the exact parameter \(j=1\) of [Nonexistence I's arithmetic](../../nonexistence/nonexistence-i-20261207/first-width-actual-excess.md). Put \(t=2-3v=(p+z-2u)/2,\ a=u-p,\ A=(S+1)/2\). The completed square and \(u=6A-3+2v\) give
\[
 18A=6(a+t)^2+2t^2-3t-5,\qquad
 3u+10=6(a+t)^2+2t^2-5t .
\]
Suppose a prime \(q\ge7\) divides \(a,t\), and \(P\mid D\) is coprime to \(q\). Then \(3x+10\equiv0\bmod q\) for each exterior prime \(x\). Writing \(n=a/q,\ m=t/q\), the next residues, in the order \(p,u,z\), are
\[
 (3x+10)/q\equiv(-3n-5m,\,-5m,\,3n+m)\pmod q .
 \tag{1}
\]
In particular \(q\nmid A\). Along any fixed negative \(v\) every such \(q\) divides the fixed nonzero \(2-3v\).

Let \(s=\sigma(P)\). Assume \(q>30s\). At a given \(q\)-digit of denominator \(Pq^d\) take the unit numerator \(U\) and singleton numerators \(c_p,c_u,c_z\) from separate copies of the subset sums of \(\mathrm{Div}(P)\). Each lies in \([0,s]\). Write \(T=c_p+c_u+c_z\). For a first nonempty digit to extend through a zero residue modulo \(q\), it must have
\[
               3U-10T=0,\qquad U=10k,\quad T=3k,\quad k\ge1 .
\]
Indeed \(3U-10T\) is a multiple of \(q\) between \(-30s\) and \(3s\). When \(45\mid P\), \(k=1\) is attained at this one level by the unit divisors 1,9 and singleton divisor 3.

Suppose further that \(n\equiv-m\bmod q\). Let \(h\) be a positive representative of \(m\bmod q\) satisfying
\[
                  2h>3s,\qquad q>9hs+30s .
 \tag{2}
\]
By (1) the carry of the first nonempty digit, after multiplying by 3, is congruent modulo \(q\) to
\[
              C=-h(2c_p+5c_u+2c_z).
\]
It is between \(-9hs\) and \(-2h\). The next digit can add only \(3U'-10T'\in[-30s,3s]\) to this carry modulo \(q\). By (2) their sum lies strictly between \(-q\) and zero. A zero residue through two places is impossible.

At **every** height \(d\ge1\), all digit levels below \(d-1\) must therefore be empty for an integral unit-and-singleton transfer. If the first occupied level were \(j<d-1\), divide by \(q^j\) and apply the same contradiction modulo \(q^2\). All allowable integral transfers using only these four mandatory divisor groups at denominator \(Pq^d\) are exactly the ones at denominator \(Pq\), since lifting the latter into the final two levels is literal. Adding any independently available integral multiple of \(D\) does not change this modular necessity. It does not follow that arbitrary physical unit digits belong to these groups.

The first obstruction uses one exterior row and the unit row; the second is simultaneous across all three singleton rows and the unit row. No restriction on \(p,u,z\) being close beyond the displayed exact arithmetic is needed for the congruence itself.

## A formal family at the correct excess and width scales

Take the square smooth part \(P=225\), \(s=\sigma(P)=403\). For every sufficiently large prime \(q\), take the first \(h>3s/2\) with
\[
                    qh\equiv-2173\pmod {2700}.
\]
It is uniformly bounded by \(3s/2+2700\), so (2) holds eventually. Take \(t=qh,\ v=(2-t)/3\), so \(v\equiv725\bmod900\) and \(v<0\). Choose arbitrarily large positive \(a\) with \(450\mid a\) and \(a\equiv-t\bmod q^2\), by Chinese remaindering. These give the desired \(n\equiv-m\bmod q\). Define \(A\) by the completed square above, \(S=2A-1,\ u=3S+2v,\ p=u-a,\ z=u+a+2t\).

Here \(v\equiv5\bmod9\). At \(9\mid a\), \(6A\equiv(3v-1)(8v-7)\equiv3\bmod9\). Also \(v\equiv1\bmod4,\ a\equiv0\bmod2\), so \(6A\equiv2\bmod4\). Thus \(A\) is an odd integer prime to 3. Since \(25\mid a,v\), \(6A\equiv7\bmod25\), and \(A\) is also prime to 5. All three exterior integers are odd. Since \(225\mid a\) and \(3v(8v-7)\equiv0\bmod225\), one has \(p\equiv u,\ z\equiv2u\bmod225\), with \(u\) a unit. Indeed \(u-(4-6v)\equiv3v(8v-7)\bmod225\). Thus the whole smooth denominator can have the requested homogeneous orientation. For any chosen even \(d\ge2\), \(D=225q^d\operatorname{sf}(A)\), with \(\operatorname{sf}\) the squarefree kernel, gives \(K=AD\) square and exactly these valuations at 3,5 and \(q\).

The singleton excess polynomial at these parameters equals
\[
   e=S(1+p+u+z+pu+pz+uz)-puz
     =S+v+v(v-1)(5-8v).
\]
At each \(q\), \(a\) can be chosen so large compared with \(t\) and any prescribed \(q^d\) that \(w^2/S\to6,\ e/S\to1\) from above, and \(S/(225q^d)\to\infty\). This remains possible for arbitrary prescribed growing even heights. Every mandatory mixed or triple exterior coin at denominator \(225q^d\) then exceeds the polynomial \(e\), since \(pu\sim9S^2\). All integral unit-and-singleton transfers from the group meanwhile collapse to level \(225q\). This does not establish a miss at that last level. It shows why availability of the first unit cancellation does not by itself guarantee further improvement from higher powers.

The three polynomial exterior values are not certified to be primes. The candidate square kernel has not been shown to satisfy \(\sigma(K)=D(2A-1)\) or supply a complete normalized row. Extra divisors of its squarefree factor are also absent from the prescribed groups. All necessary statements in the first section apply to an actual input meeting their hypotheses. The formal family establishes compatibility of the indicated arithmetic conditions. Oddness supplies the geometry, square-core setup and proper-row interpretation. The even weird number 70 has none of these prime-row or angular parameters, and the [finite sparse control](unit-midpoints.md) treats the unrestricted midpoint identity separately.

[One deterministic exact arithmetic control](common_gap_carry.py) · [Output](common_gap_carry.out)
