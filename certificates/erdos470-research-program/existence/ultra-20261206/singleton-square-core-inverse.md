# Actual square-core inversion for the two singleton exterior primes

Use the remaining normalized deficiency-three even gap from [R379](../../threehundredseventyninth/two-base-low-excess.md). A possible odd weird number in this lane has \(N=Apq\), where \(A=ha\), \(\sigma(A)=h(2a-3)\), \(3\nmid a\), and \(p<q\) are distinct fresh primes at least \(a+2\). The normalized excess is \(a-1\). The exact exterior equation and its symmetric product form are

\[
 a(2p+2q+1)=3pq+3p+3q+2,\qquad
 (3p-2a+3)(3q-2a+3)=(2a-3)^2+3(a-2).
\]

Reducing the first equation modulo 4 gives \(a\equiv3\pmod4\). It also gives \(q<2a\), since \(3p+3-2a>0\) and \(2a(3p+3-2a)-[a(2p+1)-3p-2]=4a(p-a)+5a+3p+2>0\). As \(h(2a-3)\) is odd, \(A\) is an odd square and the squarefree kernel of \(h\) equals that of \(a\). The minimum square divisor forced by \(a\) is \(a\,\mathrm{sf}(a)\).

**First formal fixture.** Any realization of \((a,p,q)=(35,43,47)\) is semiperfect, with no primitivity assumption. In units \(h/35\), the physical excess equals \(1190=1075+49+35+25+5+1\). These are distinct divisors of \(35^2\cdot43\cdot47\), with \(1075=25\cdot43\). Scaling gives an actual omission in \(N\) and taking its complement gives \(N\). The argument applies whether or not the prescribed square-core index is attainable.

## Complete constructive search at each supplied slope

For a strictly primitive completion, each \(N/r\), \(r\mid N\) prime, is deficient. Write \(r^g\Vert N\), \(W=N/r^g\). Then

\[
 0>r[\sigma(N/r)-2N/r]=h(a-1)-\sigma(W).
\]

Multiply this strict inequality by \(\sigma(r^g)\), use \(\sigma(N)=2N+h(a-1)\), and divide by \(h\). This is Cohen's component inequality in the present normalization:

\[
             (a-1)(\sigma(r^g)-1)<2apq.
\]

It bounds every possible square Euler block of \(A\) once \((a,p,q)\) are given. In particular all possible bases lie in a finite interval. The inverse-ratio method was used previously on a primitive abundant **square** in the [denominator project](../primitive-square-denominators.md). Here the square \(A\) is deficient; the strict bound comes from its full two-prime abundant completion. This permits inversion of the exact deficient core even though its own index gives no positive-excess component bound.

Start with the reduced target \((2a-3)/a\). At every step the remaining reduced ratio \(u/v\) must be the abundancy of the product of the remaining complete blocks of \(A\). Hence \(v\) divides that product. For a prime \(r\mid v\) enumerate all even heights \(g\ge v_r(v)\) meeting the component bound. Omit previously chosen bases and \(p,q\). Remove that Euler factor by setting the new ratio to \((u/v)r^g/\sigma(r^g)\) in lowest terms. The target ratios strictly decrease along any path and are below 2. A residual below 1 is impossible; a residual of 1 forces the empty product. Thus one never needs to guess a new base if no denominator remains. The finiteness of the set of possible blocks and the rule against reusing a base give termination, with no assumed bound on the rank or size of \(A\). The method constructs the actual indices, keeping the subsequent physical additive test separate.

The [primary calculation](singleton_square_cores.py) uses the symmetric product equation, tests all its positive factor pairs, selects the greatest forced denominator prime in the inverse and checks the least even-exponent square multiple of the residual denominator. Through \(a\le100000\) there are 106 formal triples and 384 inverse states. None yields an actual square core satisfying the component constraints. This excludes every strictly primitive completion in the prescribed two-singleton family over these denominators. It does not exclude unrestricted deficient cores that could only give a nonprimitive completion. A positive inverse control at the supplied ratio \(97/61\) recovers \((3\cdot13\cdot61)^2\), where cancellation makes the starting denominator contain just the last of these three primes. [Primary receipt](singleton_square_cores.out)

The [opposite order](singleton_square_cores_check.py) enumerates \(p<2\cdot100000\). With \(D=3p+3-2a\), the exact equation requires \(D(2p+2q+1)=6p^2+3p-1\); hence each divisor \(D\) recovers both \(q\) and \(a\). It then removes the least forced denominator prime, uses exact rational arithmetic and does not use the primary minimum-square abundancy comparison. Both programs include the cancelling \(97/61\) positive control. Run each with `100000` as its only argument. [Second receipt](singleton_square_cores_check.out)

## A supplier restriction for arbitrary normalized denominators

Every odd prime \(\ell\mid(2a-3)\,\mathrm{sf}(a)\) divides \(\sigma(A)\). Let \(b_\ell\) be the least odd prime factor of \(\ell(\ell-1)\). A block \(r^g\Vert A\) supplies \(\ell\), with \(r\ne\ell\) and even \(g\). When \(r\equiv1\pmod\ell\), one has \(\ell\mid g+1\). Otherwise the order of \(r\bmod\ell\) divides \(g+1\) and \(\ell-1\); it has an odd prime factor. In both cases \(g\ge b_\ell-1\). Since \(p<q<2a\) are odd and distinct, \(pq<4a(a-1)\). Consequently a strictly primitive completion requires

\[
                3^{b_\ell-1}<8a^2 .
\]

For a Fermat prime \(\ell\) the supplier must instead be \(1\bmod\ell\), and an odd such prime is at least \(2\ell+1\), giving \((2\ell+1)^{\ell-1}<8a^2\). In particular **no safe-prime denominator \(a=2s+1\ge23\) with \(s\) prime** can occur in a strictly primitive completion, regardless of either exterior prime or any core parameters. Here \(b_a=s\) and \(3^{(a-3)/2}>8a^2\) for odd \(a\ge23\), by checking 23 and multiplying by 3 on each step of two. The formal tuples at \(a=467,719,887\) illustrate this infinite criterion. No odd weird integer has been constructed.
