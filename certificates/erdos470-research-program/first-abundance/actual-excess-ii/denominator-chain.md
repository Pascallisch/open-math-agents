# Unbounded prime and height extension of the physical denominator

Nonexistence II, 7 December 2026. Retain the hypotheses, physical scaling and first residual band of [the denominator proof](denominator-lifts.md). Suppose \(m=3^{v_3(D)}5^{v_5(D)}\ge100000\). Starting with \(M_0=m\), take distinct primes \(q_j\ge7\) dividing \(D\), and heights \(1\le h_j\le v_{q_j}(D)\), subject only to
\[
 q_j\le M_{j-1}/31,\qquad M_j=M_{j-1}q_j^{h_j}.
\]
If the actual excess is missed, the two positive-residue singleton primes have the common double or half orientation modulo the entire \(M_j\). In particular \(2M_j\le w\). The constants are uniform over the ranks, heights and scales. One can apply this to the increasing list of exterior-to-\(m\) prime factors of \(D\), absorbing whole powers until the first factor larger than the displayed threshold. No bound on the partial product of reciprocal divisor sums is required.

## Persisting intervals of actual divisors

Set \(c=3\) if \(v_3(m)\ge3\), and \(c=5\) otherwise. In both cases \(n=m/c\) is divisible by 45. We build an integer interval \([L_j,R_j]\) of subset sums of \(\mathrm{Div}(M_j/c)\). Start with \(L_0=\lceil29n/90\rceil,\ R_0=\lfloor22n/45-1\rfloor\), using the smooth-core seed. Put \(l_j=cL_j/M_j,\ s_j=cR_j/M_j\). The construction gives
\[
 l_j<327/1000,\qquad s_j=s_0>48878/100000 .
 \tag{1}
\]
The resulting interval has length exceeding \(M_j/31\), including at \(c=5\).

Consider any fresh prime \(q\) and previously absorbed modulus \(P\). Suppose its top digit has the bank \([L,R]\) at \(P/c\), and some older divisor group in the same bank supplies representatives of every residue modulo \(q\), all in \([0,C]\). For any height \(h\), the following full interval exists among subset sums at \(Pq^h/c\):
\[
 \left[q^h L+C\frac{q^h-1}{q-1},\ q^h R\right].
 \tag{2}
\]
To see this, take a target in the interval, choose the lowest representative matching its residue, subtract and divide by \(q\). Repeat through \(h\) lower digits. The resulting top integer lies between \(L\) and \(R\). Different \(q\)-levels use distinct divisors. Formula (2) leaves the normalized upper endpoint unchanged. The normalized lower increase is at most \(cC/[P(q-1)]\), simultaneously at any positive height.

We prove (1) by induction on the chain. At each step choose the following residue supplier.

* For \(q=q_j\le m/31\), pick \(45\mid n'\mid n\) with \(6(q+2)\le n'<30(q+2)\), allowing the upper endpoint to be equal without affecting any estimate. Such a divisor is obtained by multiplying 45 successively by available factors 3 or 5 until reaching the lower bound: \(n\ge m/5\ge6(q+2)\), and \(45<6(q+2)\). The smooth seed on \(n'\) contains a full interval of at least \(n'/6-2\ge q\) integers, all at most \(22n'/45\le19q\). Choose \(C=19q\). Since \(q\ge7\) and \(M_{j-1}\ge7^{j-1}m\), the total normalized drift of *all* such steps is at most
\[
        {5\cdot19\over m}(7/6)^2 .
\]

* For \(q_j>m/31\) with \(q_j\le M_{j-2}/31\), the two-back group has an interval longer than \(q_j\) by the induction hypothesis. Its largest representative can be bounded by \(R_{j-2}\). The total normalized drift of all such steps is at most
\[
 {22\over45}\sum_j {1\over q_{j-1}(q_j-1)}
 \ \le\ {22\over45}\sqrt{1\over9\cdot3000}.
\]
Indeed all \(q_{j-1}\) are distinct odd primes at least 7, with reciprocal square sum at most \(\tfrac14\sum_{k\ge3}1/k^2\le1/9\). All new \(q_j>m/31\) are distinct and exceed 3225, with \(\sum(q_j-1)^{-2}<1/3000\) by the integral bound. The row comparison uses \(q_{j-1}^{h_{j-1}}\ge q_{j-1}\).

* For \(q_j>m/31\) with \(q_j>M_{j-2}/31\), the immediately preceding group has an interval longer than \(q_j\) by induction and the chain hypothesis. Use \(C=R_{j-1}\). Here \(1/(q_j-1)\le32/M_{j-2}\). Thus the total normalized drift of all such steps is at most
\[
 {22\over45}{32\over m}{7\over6}.
\]
Both cases with \(q_j>m/31\) have \(j\ge2\).

Add the three bounds to \(l_0\le29/90+5/m\). The result is below \(327/1000\) already at \(m=100000\). The initial upper endpoint gives \(s_0\ge22/45-10/m>48878/100000\). Their difference divided by 5 exceeds \(1/31\), closing the induction without dependence on the length of the chain. The proof applies unchanged to any intermediate height in the last block.

## Physical transfer at a breaking ratio

For \(q_j\le m/31\), the previous theorem already forces the orientation at its whole power, and Chinese remaindering combines it with the previous modulus. For larger \(q\), consider a first breaking height \(t\), put \(P=M_{j-1}q^{t-1},\ Q=qP\), and invert the ratio if the base orientation was half. The breaking ratio is \(2+bP\bmod Q,\ q\nmid b\).

Use the bank just proved at \(Q/c\) for both singleton rows. The second row also permits a separate extra divisor \(\Delta=Q/9\) if \(c=5\), and we set \(\Delta=0\) if \(c=3\). When \(c=5\), \(\Delta\) has 5-adic valuation \(v_5(m)\) and all the bank divisors have strictly lower valuation.

Start both centers at \(h=(9/20c)Q\), adding \(\Delta\) to the second. Round \(3h+\Delta\) to a nearest multiple \(\ell P\), and move both centers by one third the rounding displacement. Round \(i\) to the class \(-\ell/b\bmod q\); put \(j'=\ell P-2i\). The largest shift in either row from its initial center, divided by \(Q\), is at most \(1/(6q)+1/M_{j-1}\). Since \(q>m/31,\ m\ge100000\), this is below \(1/10000\), whereas both bank margins exceed \(1/200\) by (1). The choices are literal divisor sums and
\[
 (2+bP)i+j'\equiv0\bmod Q.
\]
The degree \((i+j')/Q\) differs from \(9/(10c)+\Delta/Q\) by at most \(1/(3q)+1/(2M_{j-1})<1/8000\). It lies strictly between \(0.29\) and \(0.301\) in both cases, with uniform margins to \(1/5\) and \(1/3\). The actual normalized physical shift is therefore between \(3S/5\) and \(S\), with strict asymptotic margins. Its complete unit translate covers every remaining \(S<e\le(8/5+o(1))S\). All coins in this step lie in two separate singleton rows and the unit row. This contradicts a miss and proves the orientation claim at every height.

The same argument works for every admissible chain on a given input, so their least common multiple also divides the like-prime difference. The large-prime residue obstruction in the preceding paper still applies beyond the quantitative reach of an available modulus. Primes aligned along these towers need not furnish a positive small physical shift, and existence of a compatible weird core is open.

[Exact rational checks and recurrence examples](denominator_chain.py) · [Output](denominator_chain.out)
