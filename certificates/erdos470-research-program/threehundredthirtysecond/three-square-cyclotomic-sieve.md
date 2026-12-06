# A constructive excess-six route and its cyclotomic output obstruction

Team Existence proposed \(N=3h^2\) with h squarefree and coprime to 30. Exact excess 6 is equivalent to
$$
2\sigma(h^2)=3(h^2+1).
$$
Any solution would be genuinely odd weird: its proper divisors at most 6 are contained in {1,3}, so its actual positive excess is missed. This is a targeted witness condition, not a witness.

## The output constraints, finite sieve and exact checkpoints

For each prime \(p\mid h\), the local divisor sum is \(\Phi_3(p)=p^2+p+1\). It contributes a factor of 3 exactly once if \(p\equiv1\pmod3\) and none if \(p\equiv2\pmod3\). The equation gives exactly one factor of 3 in \(\sigma(h^2)\). Every other output prime is 1 modulo 4 since it divides \(h^2+1\); it is also 1 modulo 3 by the order-three equation for any \(\Phi_3(p)\). Reduction of each local factor modulo 4 forces the unique exceptional input prime q to be 1 modulo 12 and every other input to be 11 modulo 12. Indeed \(\Phi_3(q)/3\equiv1\pmod4\) and each remaining \(\Phi_3(p)\equiv1\pmod4\).

For both types, any forbidden output prime \(l\equiv7\pmod{12}\) appears in a factor that is 1 modulo 4 after removing the one possible 3. Thus the total number of such factors, counted with multiplicity, is even. If one exists, one must be at most p: two odd primes strictly above p, including a repeated one, have product at least \((p+2)^2>p^2+p+1\). Therefore a finite sieve across forbidden prime moduli \(l\le Y\) decides the full output condition for every input prime \(p\le Y\), not just a small-prime relaxation. The exact roots are the two nontrivial cube roots of unity in each field. The standalone sieve generates the primes and roots, checking both congruences before marking. A separate small oracle literally factors every relevant polynomial through input 20,000 and reproduces all counts and both logarithmic tests.

At \(Y=5,000,000\) there are 25,095 admissible ordinary inputs, starting at 47. The exceptional class starts at 13, then 61. If q=13, the 13-output roots 3 and 9 are also forbidden among the ordinary inputs: otherwise \(13\mid\sigma(h^2)\), impossible since \(13\mid h\) and \(\sigma(h^2)=3(h^2+1)/2\). The exact integer upper bounds for the log index are 0.217502368326320 if q=13, or 0.169372521631869 if q>13, including the best exceptional contribution in each. These use the rigorous pointwise bound \(\log(1+1/p+1/p^2)<1/p+1/p^2\) rounded upwards in units \(10^{-15}\), and compare to \(\log(3/2)>152/375\) from the first two terms of the atanh series. Thus any solution of the squarefree h equation has a prime above five million, at every rank. Neither no-rank statement bounds its size or rules out such larger support.

## Forcing the complementary product

Fix \(p\mid h\), \(h=pk\), put \(e=3\) for the exceptional input and \(e=1\) otherwise. The positive integer \(U=(p^2+p+1)/e\) divides \(h^2+1\). Since \(p^3\equiv1\pmod U\), multiplication by p gives \(U\mid k^2+p\). It follows that \(p<k\) for an ordinary input, and \((p-1)^2\le3k^2\) for the exceptional input. This exact output constraint treats each input at unbounded rank and limits the relative size of a dominant base.

In the particular \(13\cdot47\mid h\) subfamily, the output factors \(61^2\) and 37 imply that \(h=611z\) has
$$
z\equiv 28354,\ 34903,\ 102774,\ 109323\pmod{137677}.
$$
The independently checked fixed-prefix final-prime quadratic for 611 is not integral, as in Team Existence's original return. This does not exclude more primes after it. A rigorous reciprocal upper bound for the unenumerated primes could be useful. The literature scout traced the genuine Yamada precedent and proposed a provisional very-large-start tail; its constants and the intermediate range do not yet close the budget. No analytic asymptotic is counted as exclusion here.

[Team Existence's construction](../existence/e6-three-square-cut-construction.md) · [Exact sieve](three-square-support.cpp) · [5-million receipt](three-square-support-5e6.out) · [Independent literal factor audit](three-square-small-audit.out) · [Source and tail scope](../literature/mod12-two-square-tail-scout.md)
