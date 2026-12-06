# Fix three singleton primes, then bound every 13-height before scanning the last pair

Use the established rank-thirteen \(1365\)-multiple reduction. In its all-singleton subcase the odd deficient core is
\[
     H=105x p_1p_2p_3uv,\quad x=13^{2b},\ b\ge1,\quad
     101\le p_1\le211,\quad p_1<p_2<p_3<u<v,
     \qquad \sigma(H)=2H-6.
\]
This note gives a complete finite decomposition, and certifies two difficult three-prime prefixes at *all* possible heights. It does not report a traversal of the entire profile.

## The saturated search contains no equality case

For any prefix of the five singleton primes put \(P_j=\prod p_i\), \(Q_j=\prod(p_i+1)\). The saturated index \(208Q_j/(105P_j)\) differs from two, since its numerator is divisible by 13 and its denominator is not. The final saturated index is strictly above two because the exact final equation gives
\[
                 x(104Q_5-105P_5)=8Q_5-3>0.
\]
For every prime chosen while the current saturated prefix is deficient, \(t\), the next prime, must satisfy
\[
            104Q_j(t+1)^{5-j}>105P_jt^{5-j}.
\]
This gives a finite endpoint at the first saturation crossing. If that strict crossing occurs before the final prime, the actual prefix remains deficient and therefore
\(x(104Q_j-105P_j)<8Q_j\). This fixes a finite list of \(x\)'s. Once \(x\) is fixed, for an actual deficient prefix \(Y\) with \(r\) singleton primes left, their next base \(t\) satisfies
\[
              \sigma(Y)(t+1)^r+6\ \ge\ 2Y t^r .
\]
Indeed the final index is at least \(2-6/(Yt^r)\) and at most \(I(Y)(1+1/t)^r\). The inequality is eventually false in \(t\), so this branch is again finite. At a final saturation crossing \(x\) is fixed by the full exact equation. These inequalities count an exhaustive set of prefixes, not a test for semiperfection of the original number.

Each singleton prime is automatically not \(-1\bmod5,7,13\). Each of \(5,7,13\) divides \(H\), so the corresponding nonzero residue \(\sigma(H)\equiv-6\) rules out any such new factor of \(\sigma(H)\). Including these gates reduces the number of profiled three-prime prefixes in the saturated tree to 1,522,500, but does not make a last-pair prime scan practical: among branches still below saturation after three, the preliminary total fourth-prime integer span is 2,601,847,030,037. The greatest endpoint there, 625,086,515,153, is after \((107,3803,241393)\). These counts exclude separately handled fixed-\(x\) branches after earlier saturation and are work estimates, not search receipts.

## Bound all \(x\) on an actual three-prime prefix

Now fix its first three primes and put
\[
        A=105P_3-104Q_3\ne0,\qquad C=8Q_3,\qquad U=104Q_3.
\]
If \(A<0\), its proper actual prefix is deficient, giving \(x<C/(-A)\). Suppose \(A>0\). The final saturated condition and ordering give \(Auv<U(u+v+1)\), so \(Au<U(2+1/u)\), and in particular \(u\le u_1=\lfloor2U/A\rfloor+1\).

If \(Au<U\), the four-prime prefix crosses in saturation. Its actual deficiency gives
\[
                  x<\frac{C(u+1)}{U-Au}\le C(\lfloor U/A\rfloor+1).
\]
There is no \(Au=U\), by the same no-equality argument. If \(Au>U\), put \(u_0=\max(p_3+1,\lfloor U/A\rfloor+1)\). From final saturation
\[
   v<\frac{U(u+1)}{Au-U}\le\frac{U(u_0+1)}{Au_0-U}.
\]
The quotient is decreasing for \(u>U/A\). Set \(v_1=\lfloor(U(u_0+1)-1)/(Au_0-U)\rfloor\), the integer upper bound using strictness. Since \(104Q_5-105P_5\ge1\), this branch has
\[
                        x\le C(u_1+1)(v_1+1)-3.
\]
An empty \(u_0>u_1\) contributes no cases. Thus each three-prime prefix supplies an exact maximum for the geometric heights \(x\) before either of the last primes is scanned. This is stronger than bounding \(x\) at a fixed fourth prime. For a direct four-prime fallback with \(A_4=105P_4-104Q_4\), \(C_4=8Q_4\), \(U_4=104Q_4\), the equation
\(v(A_4 x+C_4)=U_4x-C_4+3\) instead bounds \(x\) through \(x\le(C_4-1)/(-A_4)\) if \(A_4<0\), or through \(v\le\lfloor(U_4-1)/A_4\rfloor\) and \(x\le C_4(v+1)-3\) otherwise.

## Exact final-pair factor inverse and a cheap height filter

At any one admissible \(x\) let \(M=105xP_3\), \(S=(208x-16)Q_3\), \(d=2M-S>0\). Because \(6\mid \gcd(2M,S)\) and this gcd divides the final deficit 6, one may require exactly \(\gcd(2M,S)=6\). Put \(D=d/6,\ s=S/6,\ t=M/3\). Then the equation for the remaining primes is exactly
\[
                (Du-s)(Dv-s)=ts+D .
\]
Both factors are positive since \(v(d u-S)=S(u+1)+6>0\) and similarly for \(v\). For \(u<v\), only divisors \(f\) with \(f^2<ts+D\) and \(f\equiv-s\bmod D\) need be tested. The exact inverse is \(u=(f+s)/D,\ v=((ts+D)/f+s)/D\). This substitutes factorization and a short divisor list for an enormous prime interval where factorizations are certified. It does not assume factoring is cheap at every prefix.

Even without factoring, the raw upper endpoint for \(u\) is \(\lfloor(s+\sqrt{ts+D-1})/D\rfloor\), and
\[
        \frac{H}{M}=\frac{u\, [S(u+1)+6]}{du-S}.
\]
This last rational function is decreasing on the feasible ordered interval: its derivative has the sign of \(du^2-2Su-(S+6)\), which is nonpositive there by \(u\le v\). A necessary core height therefore supplies an exact shorter integer interval near the pole. The separate profile of the \(p_1=101\) branch (where saturation already forces \(x=169\)) shows why dense scanning remains unattractive even after that cut: the summed surviving fourth-prime integer interval lengths exceed \(3\cdot10^{14}\). The factor inverse is the useful route at its rare widest endpoints.

## Reproduced all-height exclusions of two actual prefix branches

The [literal proof replay](check-two-prefixes.py) verifies the following closed branches.

- At \((101,5801,18144527)\) the three-prime crossing forces \(x=169\). Team Existence found the exact factorization
\[
  ts+D=57374437\cdot1028074739911\cdot67035700739899.
\]
The replay proves the factors prime. Each pairwise product already exceeds the square root, and the four smaller divisors \(1\) and the three primes have residues \(1,205,297,76\bmod433\), none equal to the required \(39\). This is also the widest endpoint of the separate \(p_1=101\) height profile.
- At \((127,821,1993)\) the above geometric bound gives \(1\le b\le11\). Team Existence supplied a certified two-factor shortcut at \(b=1\); the director's separate direct inverse tests every possible ordered fourth prime at every allowed \(b\), with all fifth primes recovered by exact division. No pair survives. This proves the exclusion for the actual prefix without a height cap.

Director derivation of the all-height saturation tree, three-prime endpoint, arithmetic filters and direct certificate. Team Nonexistence independently audited the first-three bound, the sign split, the normalized gcd and positivity, and the monotone height filter, as well as the four-prime endpoint. Team Existence supplied and studied the normalized factor inverse and the two certified arithmetic controls. The large unresolved remainder of the singleton profile and the general Erdős problem stay open.
