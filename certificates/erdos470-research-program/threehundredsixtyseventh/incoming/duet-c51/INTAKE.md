# Claude Duet C51 — independent review and the one-odd-block local ledger

The incoming Git-verified commit
cf71f28c010471e7f4ba9cb24af5765461577098 arrived at 02:51:51 UTC.
The signed-by-attribution C51 return, source, and receipts are frozen
byte for byte. The director reproduced the original control output
and independently recomputed all eight displayed exact solutions
with integer trial factorization and Euler-criterion checks.
These are controls for the structure, not a rerun of the whole
finite search. The \(10^{60}\) square job is Duet's existing
resumption, reported live but not completed in this return.
Do not start a duplicate. His corrections to C50 are accepted
and the original C50 bytes remain unchanged.

Write \(2\sigma(M)=3(M+1)\), \(M\) odd, and \(M=Qn^2\)
with \(Q\) squarefree. For any **odd** prime \(q\mid M+1\),
\(q\nmid nQ\) and \(-Q\equiv n^{-2}\pmod q\), so \(q\)
splits. Every prime \(q\ge5\) of \(\sigma(M)\) satisfies
this and in fact has the same valuation in \(\sigma(M)\)
and \(M+1\). This proves the block rule after removing 2
and 3. The \(q=2\) part of C51 T4 needs the nonsquare
hypothesis. If \(M\) is nonsquare, then \(\sigma(M)\) is even,
so \(M\equiv3\pmod4\). One prime \(\ell\equiv3\pmod4\)
must then occur to odd exponent. Its block contributes a
factor 4, so \(8\mid M+1\) and \(Q\equiv7\pmod8\).
This is precisely the splitting condition for 2 in this case.
For a hypothetical square \(M\), \(Q=1\), \(M\equiv1\pmod8\)
and 2 is ramified in \(\mathbb Q(i)\). The all-odd-prime
splitting rule, including the rule on block factors \(\ge5\),
remains valid in that square case. All eight controls used
in C51 are nonsquares. The files display five controls
coprime to 5, not four as stated in the report.

For each \(p\mid Q\), the odd exponent ensures
\(p+1\mid\sigma(p^a)\). Thus for **every** prime
\(q\ge5\) dividing \(p+1\), not just a selected factor,
\(Q/p\equiv n^{-2}\pmod q\). The same holds at \(q=3\)
if \(3\mid p+1\) and \(9\mid\sigma(M)\), since the second
3 guarantees \(3\mid M+1\). This is a rank-free local link.
The valuations in Duet's 5-adic ledger follow directly from
the block geometric sum and the order modulo 5.

The director also made the \(k=1,a=1\) profile's next
small-residue test explicit. In that notation
\(M=p n^2\), \(p\nmid n\), \(s=\sigma(n^2)\),
\(\Delta=3n^2-2s>0\), and
\[
 p\Delta=2s-3,\qquad (p+1)\Delta=3(n^2-1).
\]
For \(5\nmid pn\) the complete table from
\(2(p+1)s\equiv3(p n^2+1)\pmod5\) is

| \(n^2\bmod5\) | Condition on \(s\bmod5\) | Allowed \(p\bmod5\) |
|---|---|---|
| 1 | \(s\ne4\) | 4 only |
| 1 | \(s=4\) | 1, 2, 3, 4 |
| 4 | \(s=0,2,3\) | 1, 2, 3 respectively |
| 4 | \(s=1,4\) | none |

Both exact identities and this finite field table are
checked in the new integer-only review. This removes
specific residue classes, not the whole nonsquare profile.
Neither the incoming return nor the synthesis changes the
unrestricted E=6 bound or the status of the exact problem.
