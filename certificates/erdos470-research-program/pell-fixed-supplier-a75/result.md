# A fixed proper prime divisor on A-75

On Team Existence’s A-75 progression, \(292622413\) is a proper prime factor of the required supplier \(U+1\) at every index. Consequently the entire progression and every signed refinement fail this supplier’s primality requirement.

Write \(u=21339984,\ t=u^2-5=455394917120251\), and \(U+y\sqrt t=(u+\sqrt t)\eta^n\), where \(\eta\) is the fundamental positive norm-one unit of the integral Pell equation. The published A-75 representative \(n_0\) has residue \(125051886\) modulo \(292622412\). Its progression period \(W\) is a multiple of \(\operatorname{lcm}(1,\ldots,10000001)\). [A-75 representative](../norm-five-orbit-prime-obstruction/quartic48-seed-nine-moved-roster.tsv) · [Period construction](period-source.md)

Set \(p=292622413\). Trial division proves it prime. Euler’s criterion gives \((t/p)=1\). The norm-one group in the split quadratic ring modulo \(p\) thus has order \(p-1=2^2\cdot3\cdot29\cdot41\cdot20509\). Every factor at its full prime power is at most \(10000001\), so \(p-1\mid W\). Computing the ordinary continued fraction of \(\sqrt t\) through its first period of 36606346 terms gives \(\eta=(191814286,121670018)\) modulo \(p\). Pairwise polynomial multiplication with \((\sqrt t)^2=t\) gives

\[
(u+\sqrt t)\eta^{125051886}\equiv -1+85053678\sqrt t\pmod p .
\]

This point is fixed on \(n_0+W\mathbb Z\), hence \(p\mid U+1\). Both real embeddings of \(u+\sqrt t\) and \(\eta\) are positive, so \(U+1>0\). Equality \(U+1=p\) would require \(t\mid(p-1)^2-5\) by \(U^2-5=ty^2\). The remainder is \(13631586090551\). Therefore \(U+1\) is composite throughout A-75.

Run the standard-library Python command from this directory.

~~~sh
python scout-check-a75.py
~~~

The program rebuilds the unit from \(t\), includes the full A-75 representative, and verifies primality, the factorization and exact unit order. Its inputs are independent of the team’s supplier scan and stored unit binary. [Full check](scout-check-a75.py) · [Exact output](scout-check-a75.txt)

Team Existence discovered the fixed divisor. The literature scout independently reconstructed the full continued fraction. The director checked the modular multiplication, the divisibility of the period, and properness using the norm identity. Dot’s external review is pending.
