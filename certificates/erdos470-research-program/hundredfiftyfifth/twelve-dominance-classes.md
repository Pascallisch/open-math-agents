# Twelve exponent classes with no dominant sole odd block

Use the [preceding exact quotient](../hundredfiftyfourth/dominant-odd-block.md). Suppose \(V=r^a U\), with unique odd-exponent prime \(r\) and \(U=Z^2\), is an odd exact precursor coprime to 906465. If \(r^a\ge U\), then \(1\le k<A\) because \(AU=r+kR_a>kr^a\). Also \(k\equiv16\bmod24\). There are only 360 integers to check for each specified successor residue. We use the exact character test for every divisor \(w>1\) of the starting successor \(m_0=a_0+1\), together with the two quotient congruences and unit squares modulo \(2B\) and 5.

For each of these twelve residues the checks exclude the dominant block:
\[
 a_0\in\{5,11,23,29,35,55,65,69,71,79,87,89\}\pmod {7\,657\,816\,320}.
\]
We selected starting exponents \(3\le a_0<100\) whose successors divide the period, and report only survivors of the previous character-only screen. For \(a_0=5,29,65,69,89\), the quotient values before the modulo 5 cut are respectively \(\{2464,6064,8584\},\{2464\},\{2464\},\{328,8488\},\{2464\}\). For the other seven there are no quotient values even before modulo 5. Thus these are not exclusions already implied by the numerator signatures alone.

For the entire class \(a\equiv a_0\bmod T\), the identities preserve \(R_a,r^a\) modulo \(A,2B,5\) by the previous transfer. Since \(m_0\mid T\), all mandatory divisors of \(m_0\) still divide \(a+1\). The fixed polynomial signs already used at \(a_0\) are still required, even if the larger exponent brings additional ones. Hence the same empty local test excludes \(r^a\ge U\) throughout each progression. This neither covers every residue class nor excludes the square-dominant branch.

[Director's monic cyclotomic-division replay](check-fixed-exponent-local.py) · [Team Nonexistence’s independent proof and replay](dominance-classes-independent-audit.md)
