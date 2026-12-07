# The two ends of the unit row at the common-gap excess

Nonexistence II, 7 December 2026. Retain the notation of the [common-gap carry proof](common-gap-carry.md). In the near-midpoint \(j=1\) family write \(C=e-S=v+v(v-1)(5-8v)>0\). A positive actual excess of \(Kpuz\), when the prime and core conditions hold, is \(D(S+C)\).

## Starting from the full core

Begin with the whole physical unit row, whose sum is \(DS\). Permit removal of any mandatory unit divisor from the \(Pq^d\) group and addition of any mandatory singleton divisors. At the lowest level of a net integral change the congruence becomes
\[
                   -3U-10T\equiv0\pmod q,
\]
where \(U\) is the removed unit numerator and \(T\) the total added singleton numerator. If \(q>33\sigma(P)\), the integer lies strictly above \(-q\) and at most zero. Thus both are zero. Repeating the argument through all lower levels reduces every net integral change in this construction to the original denominator \(P\), at any height. This only uses \(q\mid a,t\); the second-level sign assumption is unnecessary.

With \(P\) fixed, the remaining possible unit removals have normalized sum at most \(\sigma(P)/P\). Any nonempty singleton selection costs at least \(p/P\sim3S/P\). If \(0<C=o(S)\) these options cannot produce the required increment \(C\) for sufficiently large \(S\). A mixed addition is also too costly if \(pu/(Pq^d)>e\), since even removing all the true unit row cannot raise the exterior budget above \(e\). This gives an actual obstruction to this use of the full unit row for every qualifying physical input. Arbitrary other unit removals stay available in an actual core.

## Starting with the four mandatory groups

In the formal family with \(P=225\), choose \(a\) sufficiently large for each \(q\) and prescribed even \(d\) that
\[
       Pq\big(C+w+|v|+1\big)=o(S),\qquad C+|t|=o(a),\qquad
       S/(Pq^d)\longrightarrow\infty .
\]
The CRT leaves arbitrarily large choices at fixed \(q,v,d\). Here \(C/(|v|+1)\to\infty\) as \(q\to\infty\).

The whole mandatory four-row alphabet misses the exact polynomial \(e\) at these parameters. To see this, the previous theorem reduces an integral representation to \(Pq\). Put \(T_0,T_1\) for the unscaled singleton totals at the low and high levels, bounded by \(3\sigma(P)\). Across the four groups the unit contribution is at most \(\sigma(P)(q+1)/(Pq)\) in normalized units. The exterior contribution is
\[
        \frac{3S}{Pq}(T_0+qT_1)+O_P(w+|v|).
\]
Equating to \(S+C\), the integer \(T_0+qT_1-Pq/3\) must vanish. Since \(P/3=75\) and \(0\le T_0<q\), this gives \(T_0=0,T_1=75\). The low unit digit must also be zero. Write the three remaining high singleton coefficients \(B_p,B_u,B_z\) and the high unit coefficient \(B_0\), so
\[
                 C={2v\over3}
                   + {a(B_z-B_p)+2tB_z+B_0\over P}.
\]
All four coefficients are bounded by \(\sigma(P)\). As \(C+|t|=o(a)\), the equality implies \(B_z=B_p\) eventually. Its right side is now \(O_P(|v|+1)\), smaller than \(C\). The mixed rows exceed the budget by the stated choice of \(a\). In particular this is a true nonrepresentation in the specified finite alphabet at the exact polynomial target. The construction has the primality and core-existence limitations recorded in the main proof.

## A single actual digit that would repair the last level

Take the displayed control's residues \(q\equiv107\pmod{225},\ p\equiv u\equiv154\pmod{225}\), with \(3p+10\equiv0\bmod q\). Set \(d_0=D/(225q)\). The literal selection
\[
       3p\,d_0,\qquad d_0,\quad9d_0,\quad qd_0,\quad3qd_0
\]
has normalized total \(Y=(3p+10+4q)/(225q)\), an integer because \(3\cdot154+10+4\cdot107=900\). The first coin is a singleton exterior, and the other four are genuine distinct unit divisors. If \(Y-C\in[0,S]\) the coarse digit \(D(Y-C)\) is present under the original complete-row hypothesis. If a representation of it contains all four displayed unit coins, deleting them gives
\[
                       J={pD\over75q}-DC .
\]
Whenever \(J\) is an actual unit subset sum, omit those divisors from the whole unit row and include the single exterior divisor \(pD/(75q)\). This gives \(D(S+C)\) exactly. Thus a miss forces \(J\notin U(K)\), and every representation of the **known** coarse digit \(D(Y-C)\) must omit at least one of the four specified coins. Both \(Y-C>0\) and \(Y-C<S\) hold in the growing controls above. The missing digit is on the scale \(S/(25q)\) in units of \(D\). This last criterion uses physical unit divisors outside the mandatory group whenever they are available. The same calculation works with \(u\) in place of \(p\).

## Including the guaranteed copies of the whole quotient \(A\)

This obstruction holds for any \(Q\mid D\) at the \(j=1\) parameters. Allow both genuine core groups
\[
      (D/Q)\operatorname{Div}(Q),\qquad A(D/Q)\operatorname{Div}(Q)
\]
on all exterior and unit rows, even if some coins would be duplicated across the groups. The following upper bounds allow the duplicates. Write \(r=-v\ge7,\ t=2+3r,\ C=8r^3+13r^2+4r\), \(L=24r+28\). Assume the finite scale conditions
\[
 \sigma(Q)\le2Q,\quad p\min(u,A)>Qe,\quad
 a>Q(C+L+1),\quad A>2Qa+Q(C+L+1).
 \tag{3}
\]
The first holds for every divisor of a deficient core. Then the two groups cannot supply the physical \(E\), either starting with no coins or starting with all actual unit divisors and removing coins from those two groups. These statements concern the specified construction. Any additional factors of \(A,D\) may supply decisive divisors.

Every \(A\)-scaled exterior term and every mixed exterior term exceeds the whole budget under (3). In a representation starting with no coins, let \(c_p,c_u,c_z\) be the remaining singleton numerators, \(T=c_p+c_u+c_z\), and \(B,B_0\) the coefficients of the \(A\)-scaled and original unit groups. Each of the five separate coefficients is at most \(\sigma(Q)\). The exact physical equation would require
\[
 (6T+B-2Q)A+(c_z-c_p)a+(2v-3)T+2tc_z+B_0=Q(C-1).
\]
The last three terms have absolute sum at most \(LQ\), since \(T\le6Q,\ c_z,B_0\le2Q\). Also \(|c_z-c_p|\le2Q\). The last inequality in (3) forces the integer \(6T+B-2Q\) to vanish. The preceding one then forces \(c_z=c_p\). This leaves \(Q(C-1)\le LQ\), impossible for \(r\ge7\). If starting from the full unit row, put \(B,B_0\) for the removed numerators. The same equation has leading coefficient \(6T-B\), last term \(-B_0\), and right side \(QC\). The same two integer comparisons give the contradiction.

For any prescribed \(q,d\) in the preceding formal family, \(Q=225q^d\) satisfies the index bound. Increasing the admissible \(a\) makes every other inequality in (3) hold. This identifies an obstruction even after including actual copies of \(A\) at every available denominator level. The unknown unit digit \(J\) above quantifies what a further physical divisor selection would need to supply.

[Small exact readback](common_gap_target.py) · [Output](common_gap_target.out)
