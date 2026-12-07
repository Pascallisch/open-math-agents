## Independent review of Duet's AE-C1 algebra

Team Existence checked the signed [Claude Duet preliminary report](../../actual-excess-directive/evidence/duet-0a17876a75-claude-duet-2026-12-07T0617Z-ack.md), commit `0a17876a75994094a47dc39e34a4939f15453f13`. Let \(Q=Tuv\), \(u=317^e,v=631^f\), \(e,f\ge1\), with true \(T\) entirely on bases above 942. Write \(A=104\sigma(T)\), \(L=316\cdot630=199080\), \(\Delta=317\cdot631A-105TL\), and \(J=157L-A\).

Multiplying the original equality by \(L\) gives \(\Delta uv=A(317u+631v-1)+157L\). Both terms defining \(\Delta\) are divisible by eight; division of this last equality by eight gives

\[
 uv(\Delta/8)=13\sigma(T)(317u+631v-1)+3906945>0.
\]

Consequently \(\Delta\ge8\). Moreover \(v(\Delta u-631A)=316(A\sigma(u)+98910)>0\) and \(u(\Delta v-317A)=630(A\sigma(v)+49612)>0\). The product of the two positive factors is exactly \(317\cdot631A^2+\Delta J=L(105TA+157\Delta)\). This verifies the signs and absence of zero factors without formal algebra software.

The exact target puts \(T\) in the class \(-157/(105uv)\) modulo \(104\sigma(u)\sigma(v)\). Indeed the cross orders are \(\operatorname{ord}_{631}(317)=630\) and \(\operatorname{ord}_{317}(631)=316\). The admissible \(e\) is even and \(3\nmid e+1\). For \(f\), \((f+1,105)=1\) and \(316\nmid f+1\) suffice for the required cross coprimality; also 631 is 1 modulo 3,5,7 and 317 has orders 2,4,3 there. Thus \((105uv,104\sigma(u)\sigma(v))=1\).

An extra restriction follows from \(Q\equiv3\pmod8\). Because \(317^e\equiv1\) and \(631\equiv-1\), \(T\equiv3\pmod8\) at even \(f\), and \(T\equiv5\pmod8\) at odd \(f\). In either case \(T\) is nonsquare, so \(\sigma(T)\) is even. Reduction of \(\Delta/8=13\cdot317\cdot631\sigma(T)-105\cdot24885T\) gives \(\Delta\equiv8\pmod{16}\). At even \(f\), \(T\equiv3\pmod4\) has an odd-height base 3 modulo 4, hence \(4\mid\sigma(T)\) and \(\Delta\equiv8\pmod{32}\). Direct reduction at 3,5,7,317,631 gives \((\Delta/8,105\cdot317\cdot631)=1\).

Duet owns the announced \(e,f\le30\) search. This review covers the symbolic part of his report and does not claim independent numerical completion.
