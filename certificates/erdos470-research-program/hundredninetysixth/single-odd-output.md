# Odd weird numbers with only one distinct odd output prime

Call an odd prime dividing \(\sigma(N)\) an odd output prime. The new referee-verified four-contributing-block theorem makes a singleton output support a natural, much stronger constraint than a bound on the number of input factors. The following results place no bound on that number, on the exponents, or on the size of \(N\).

- If the sole odd output prime is 3, an odd abundant \(N\) must be squarefree and divisible by 3. An odd weird \(N\) in this class would also need at least four contributing blocks and a positive excess of exact 2-adic and 3-adic valuations both one.
- No odd weird \(N\) has its sole odd output prime in \(5\le\ell\le313\). In fact these cases are deficient except possibly \(\ell=31\), where every abundant \(N\) has a specified semiperfect divisor.
- If an odd abundant \(N\) has sole odd output prime \(\ell>313\), at least two input exponents are even. For each such block its successor length \(e+1\) is an odd prime dividing \(\ell-1\), and its whole geometric sum is a power of \(\ell\).

These are output-structure results, not an exclusion of arbitrary odd weird numbers.

## The exponent menus

For any \(p^e\parallel N\) write \(n=e+1\). For every divisor \(d\ge3\) of \(n\), Bang–Zsigmondy gives a primitive prime divisor of \(p^d-1\) whose order is \(d\). It is odd and divides \(\sigma(p^e)\). The exceptional cases of the theorem do not apply to odd \(p\) and \(d\ge3\). At any fixed \(p\), two different \(d\)'s cannot use the same primitive prime. Thus there is at most one \(d\ge3\).

For even \(e\), \(n\) is an odd prime dividing \(\ell-1\), and \(\sigma(p^e)=\ell^u\) for \(u\ge1\). For odd \(e\), the only options are \(e=1,3\). A cube satisfies \(\sigma(p^3)=(p+1)(p^2+1)\), the two factors have gcd 2, and \((p^2+1)/2>1\) is odd. Hence \(p+1\) must be a power of 2 and \((p^2+1)/2\) a power of \(\ell\). A non-Mersenne singleton instead has \(p=2^a\ell^b-1\), \(a,b\ge1\). A divisor sum with **no** odd output requires only Mersenne singletons and cannot be abundant by the product bound below.

For \(\ell=3\), the even menu is empty and the cube would require \(p^2\equiv-1\pmod3\), impossible. Thus the squarefree input set is contained in \(p=2^a3^b-1\) for \(a\ge1,b\ge0\). Omitting 3, a finite rectangle and the elementary bound \(1/(2^a3^b-1)\le2/(2^a3^b)\) give total reciprocal sum \(<33/50\). Hence the index is \(<\exp(33/50)<2\). In a weird candidate with this output, at least four contributing blocks imply \(v_3(\sigma(N))\ge4\); with squarefree \(3\mid N\) this gives \(v_3(E)=1\). Abundance needs more than one prime, giving \(v_2(\sigma(N))\ge2\) and \(v_2(E)=1\). [Exact rectangle and rational tail](check-single-output-exception.py) · [Completed external contributing-block audit](dot-complete-verdict.md)

## Uniform envelope when the sole output is at least five

Overcount the Mersenne contribution by exponents 3 at each Mersenne prime. The initial factors are \(3,7,31,127\); remaining prime lengths are odd \(j\ge11\). Put \(p_j=2^j-1\). Then
\[
\sum_{j\ {\rm odd}\ge11}1/p_j\le\frac{4}{3\cdot2047},\qquad
\sum_{j\ {\rm odd}\ge11}1/p_j^2\le\frac{16}{15\cdot2047^2}.
\]
Since \(I(p^3)=(1+1/p)(1+1/p^2)\), the tail is at most \(1/(1-U-V)\) for these two upper bounds \(U,V\), using \(\exp(t)\le1/(1-t)\). With the four exact cube factors the Mersenne bound \(M\) is \(<901/500\).

The sum of reciprocals for non-Mersenne singleton candidates dominates their log-index. For \(\ell\equiv2\bmod3\), exclude \(a+b\) even, since then \(3\mid 2^a\ell^b-1\). The reciprocal sum is at most
\[
\frac{4\ell}{4\ell-1}\frac{\ell+2}{3(\ell^2-1)}\le35/342
\]
(the factor \(4\ell/(4\ell-1)\) uses the smallest permitted product \(4\ell\)). For \(\ell\equiv1\bmod3\), \(a\) must be odd, giving \(2\ell/(2\ell-1)\cdot 2/[3(\ell-1)]\). This is less than \(35/342\) for \(\ell\ge13\). At 7 remove \((a,b)=(3,1)\), whose candidate is composite, subtracting its term \(1/52\) in the same upper-bound sum. The bound is then also below \(35/342\). Thus if there are no even exponents, the total index is less than \((901/500)(1109/1000)<2\), using \(\exp(35/342)<1109/1000\). This recovers a continuous, all-output-primes assertion, not just the finite list below.

To include the even menu at a specified \(\ell\), for each odd prime \(n\mid\ell-1\) and \(e=n-1\) test \(\ell^u=\sigma(p^e)\) for \(1\le u\le6e\). This is a single integer-root check because
\[
p^e<\sigma(p^e)<(p+1)^e\qquad(p\ge2,e\ge2).
\]
One may even overcount exact odd composite roots. For \(u=ek+s\) with \(1\le s\le e\) and \(k\ge6\), the bound \(\sigma(p^e)<2p^e\) forces \(p>\ell^k\). At most one base arises per \(u\), and its log-index is at most \(1/(p-1)\le\ell^{-k}\). Thus this entire unknown tail is at most \(e\ell^{-6}/(1-\ell^{-1})\) in log-index. For a finite solution that is a Mersenne base, only its increase over the already counted cube can increase the envelope. Multiplying possible contributions independently is an upper bound even when several choices cannot coexist at a base.

Two exact programs (separate integer-root and bisection methods) agree that \(5\le\ell\le313\) gives a strict upper bound below two at every prime except 31. They use \(\exp(t)\le1+t+t^2/[2(1-t/3)]\) for \(0\le t<3\), so the comparisons are rational rather than floating point. [Primary replay](single-output-envelope.py) · [Results](single-output-envelope.out) · [Independent bisection replay](team-nonexistence-single-output.py)

## Resolve 31 and constrain larger outputs

At 31 the only finite even solution is \(5^2\), and no cube is possible since \(31\equiv3\bmod4\). Use the sharper singleton product, enumerating \(p=2^a31^b-1\) with \(1\le a<15,\ 0\le b<4\) and covering its infinite complement by an exact geometric sum. More precisely the omitted singleton log-index sum is at most
\[
2\frac{31}{30}\left(2^{1-15}+31^{-4}\right).
\]
The exact rational ceiling for all allowed blocks is less than \(2.001433\). Removing any of \(3,5^2,7,31,61,127,991\) makes it less than 2; the weakest removal is 991. Consequently every abundant member contains the core
\[
N_0=3\cdot5^2\cdot7\cdot31\cdot61\cdot127\cdot991=124947683175.
\]
Its exact excess is
\[
9{,}654{,}578=9{,}439{,}275+215{,}047+217+35+3+1,
\]
a sum of six distinct proper divisors of \(N_0\). This proves semiperfection of the core and all its multiples directly. [Finite product and certificate](check-single-output-exception.out)

For \(\ell>313\), the first four Mersenne bases \(3,7,31,127\) cannot be cubes: their odd cube factors are \(5,25,481=13\cdot37,8065=5\cdot1613\). Their singleton factors with all later Mersenne cube factors give a cap \(<159/100\), with the same geometric length bound. If at most one even block is present, its extra factor is at most \(5/4\) for \(p\ge5\), and at most \((3/2)/(4/3)=9/8\) if it is at 3. The singleton log-index bound is \(<(2\ell/(2\ell-1))/(\ell-1)<1/300\). The resulting total is \(<(159/100)(5/4)(300/299)<2\), a contradiction.

The remaining low-output possibility at 3 is **not solved** by these bounds. For \(\ell>313\) the exact coupling is between two or more different bases whose odd-prime-length geometric sums are powers of the same \(\ell\). That is a different obstruction from a bound on total rank.

Team Nonexistence proved the uniform all-odd-exponent envelope and independently reproduced the finite even inversion. Team Existence independently checked the sole-3 reciprocal obstruction and resolved the 31 envelope with the director, both finding the same direct excess certificate. The director combined the exact output menus, finite envelope, large-output at-least-two-even conclusion and the external independent four-contributor verdict.
