# Excess four and a dominant square prime block

Suppose \(N=p^2M\) is odd, \(p\) prime, \(p\nmid M<p^2\), and \(\sigma(N)=2N+4\). Write
\[
 F=\sigma(p^2)=p^2+p+1,qquad
 C=p\sigma(M)-2(p-1)M .
\]
By the [exact normalized block identities](../threehundredthirtysixth/general-block-dyadic-floor.md), \(FC=2M+4p\) and \(p^2C=\sigma(M)+4(p-1)\). The former gives \(C>0\) and \(C\equiv2\pmod4\), since \(F\) is odd, \(M\) is odd and the right side has valuation one. If \(C\ge6\), then \(M=FC/2-2p\ge3F-2p>p^2\), contradicting dominance. Thus \(C=2\) and
\[
 M=p^2-p+1,\qquad
 \sigma(M)=2p^2-4p+4=2[(p-1)^2+1].
\]
Conversely, if an odd prime \(p\) solves this cofactor equation, \(p^2M\) has excess four and satisfies this dominance assumption. Indeed \(M\equiv1\pmod p\) and substituting the two polynomials verifies multiplicativity and the target equality.

## Every solution would settle the existence question

The divisor sum of \(M\) has 2-valuation one. Thus \(M\) has exactly one odd-height prime \(q\), with base and height both 1 modulo 4, and \(M\equiv1\pmod4\). Since \(p^2-p+1\equiv2-p\pmod4\), this forces \(p\equiv1\pmod4\). If \(p\equiv-1\pmod3\), LTE on \((p+1)(p^2-p+1)=p^3+1\) gives \(v_3(M)=1\), contradicting the unique odd-height base being 1 modulo 4. Hence \(p\equiv1\pmod{12}\). Each prime divisor \(r\) of \(M\) is different from 3 and has \(\operatorname{ord}_r(p)=6\): its order divides 6 but not 3, and order 2 would give \(r\mid3\). Thus \(r\equiv1\pmod6\).

In particular \(N\) is 3-free. The only subset of distinct odd positive integers summing to 4 is \(\{1,3\}\). By the complementary excess test, any actual solution in this lane would be odd weird.

## A rank floor without a cap on primes or heights

The required abundancy is
\[
 \frac{\sigma(M)}M=2-\frac{2(p-1)}{p^2-p+1},
\]
which increases for \(p>2\). If there are \(k\) input bases, the product of \(r/(r-1)\) over the first \(k\) primes \(r\equiv1\pmod6\) bounds this abundancy from above. The first 182 such factors have product below \(19999/10000\), already below the required ratio for \(p\ge20001\). For \(p\le20000\) even the product of the first eight bases exceeds \(20000^2>M\); only seven distinct bases could fit. Their saturation is below the required ratio at \(p=13\), the first possible input. Both checks are exact in the attached replay. A separate check iterates the product lower cutoff on \(p\) for each of the 182 ranks. Thus at least 183 distinct bases are required in \(M\), or at least 184 in \(N\).

## A size floor from the ordinary and marked heights

Every odd prime dividing \(\sigma(M)\) is 1 modulo 4, as it divides \((p-1)^2+1\). No local divisor sum can supply a factor 3. Since every input base is 1 modulo 3, this excludes any local height \(e\equiv2\pmod3\). In particular each ordinary even height is at least four. Furthermore if its base is 1 modulo 4, then \(\sigma(r^e)\equiv e+1\pmod4\) and the output restriction forces \(4\mid e\). The marked \(q\) is 1 modulo 12. In its local sum, \(\sigma(q^e)/2\equiv1\pmod4\), so
\[
 \frac{q+1}{2}\frac{e+1}{2}\equiv1\pmod4.
\]
This follows by grouping odd powers in pairs and using \(q^2\equiv1\pmod8\). Thus \(e\equiv q\pmod8\). Also \(q\equiv M\equiv 2-p\equiv p\pmod8\). Consequently if \(p\equiv13\pmod{24}\), then \(e\equiv5\pmod8\), and the initial \(e=5\) is forbidden by the absence of 3. The marked height is at least 13 in this branch.

We use 50 verified odd primes \(s\equiv3\pmod4\) through 503, besides 3, to give lower costs on ordinary blocks. For each \(r\equiv1\pmod6\), test even heights from 4 to 32 against the preceding residue conditions and against \(s\mid\sigma(r^e)\). If no tested height is allowed, 34 is a safe lower bound. For \(r\equiv1\pmod s\) the modular test uses \(e+1\); otherwise it uses whether \(r^{e+1}\equiv1\pmod s\), by the geometric identity. The replay independently evaluates each test by literally summing the modular powers as well.

At least 182 ordinary distinct blocks are needed. Sorting their lower costs \(r^{e_{\min}(r)}\) gives 182 least possible costs, with the last cost equal to \(6271^4\). No untested prime \(r\ge15001\) can have a smaller cost, since all ordinary heights are at least four. Multiply these costs by the separate marked lower bound \(13\), or \(13^{13}\) if \(p\equiv13\pmod{24}\). Even allowing optimistic overlap of the marked and ordinary minimizers can only decrease this lower product. Inverting \(M=p^2-p+1\) and evaluating \(N=p^2M\) gives
\[
      N>2\cdot10^{4753}\quad\text{in all cases},\qquad
      N>10^{4780}\quad\text{if }p\equiv13\pmod{24}.
\]
No hypothesis bounds the other prime bases, their heights or the number of factors. These are bounds for this specific dominant-square family, not for all odd weird numbers, and no solution of the defining cofactor equation is known.

## How this fits the other dominant excess-four cases

For a dominant singleton, the usual almost-perfect reduction still gives \(p=2M-5\) and \(\sigma(M)=2M-1\). For a dominant full block of height at least three, \(F-Q\ge1+p+p^2>2p\) forces \(C=1\) by the general dominance argument. Its cofactor is square, the height is odd, \(v_2(F)=1\) because \(\sigma(N)=2(N+2)\), and \((2/p)=1\). Hence \(p\equiv1\pmod8\) and \(a\equiv1\pmod4\), with \(a\ge5\). The dominant height-two case above is the only possible dominant block at even height in an excess-four solution. The two other shapes are not ruled out in general; see [the split-diagonal subcase](split-dominant-block.md) for an additional infinite exclusion.

## Reproduction and credit

Run `python -B excess-four-dominant-square.py` for the prime generation, both exact rank proofs and both modular weight definitions. The director derived the rank and lower-cost synthesis. Team Nonexistence independently audited the polynomial reduction, the unique odd-valuation step, and the order and weirdness checks. A separate computation by Team Nonexistence used different prime generation and geometric-sum code and obtained exactly the same 183-base rank floor and 182 least weighted ordinary costs.
