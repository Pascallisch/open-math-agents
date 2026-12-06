# Prior prime substitutions at a least odd weird integer

Suppose N is the least odd weird integer, p∥N, h=N/p, S=σ(h), d=2h−S and E=σ(N)−2N. The strict d>0 holds since any proper abundant divisor would be a smaller weird or have its own representation, either contradiction; a perfect divisor also supplies a representation of N. Thus E=S−dp>0.

For EVERY odd prime q<p, q∤h, with q>S/(d+1),

    E+d(p−q) is a subset sum of the PROPER divisors of h.

Indeed hq is smaller and abundant since its excess is S−dq>E. It is therefore semiperfect. In an exact representation hq=x+qy, x is a sum of full h-divisors and y a sum of proper h-divisors. Put j=h−y. Then j≥d and x=jq≤S, so q>S/(d+1) implies j=d. Complementing x among all h-divisors represents S−dq=E+d(p−q), which is less than S/(d+1)≤S/2<h. Hence all selected divisors are proper. Conversely if S−dq is an h-subsum it is an omission of the excess for hq, so this is an equivalence on the range. The boundary equality S=(d+1)q cannot occur for odd q since (q+1)S=q(2h+1) would have opposite parities.

The range is needed even for ordinary odd semiperfect numbers. At h=441=3²7², S=741, d=141, q=5 the excess is 36. It is omitted using 35+1 in hq, whereas none of the h-divisors sum to 36 (those ≤36 are 1,3,7,9,21 and the target is absent). This example lies just below S/(d+1). Minimality is used only to force semiperfection of each smaller substituted hq.

At E=2 an entire interval of preceding primes therefore forces the integers 2+d(p−q) to be represented on one and the same deficient core h. If p−q<(P⁻(h)−2)/d in this interval, then 1<2+d(p−q)<P⁻(h), impossible. The theorem is effective without any rank restrictions but does not guarantee a prime q in the required narrow interval. For the family with d=1 it recovers the director’s odd-almost-perfect predecessor test by complementing among proper h-divisors.

The width of the interval below p is (p−E)/(d+1). At E=2, using d=2(h−1)/(p+1), this interval even contains the previous odd integer p−2 if and only if p³−3p²>4N. Thus at most two input primes can yield any exchange constraint, and a balanced putative E=2 input escapes all these tests. The odd primitive abundant number 8925=3·5²·7·17 has E=6 and all its singleton exchange intervals empty, including at 7 and 17. Each one-prime deletion is deficient; the excess 6 is attained using 1+5.

At a fixed deficient h there is also a spacing law for every same-excess completion, with no prime or rank conditions. For coprime Q put s(Q)=σ(Q)−Q and g=gcd(σ(h),2h). Then dQ=σ(h)s(Q)−E. For any two actual completions Q,Q′, there is an integer z such that Q−Q′=zσ(h)/g and s(Q)−s(Q′)=zd/g, since gcd(d,σ(h))=g. In particular g divides E. Any completion Q≤σ(h)/g precludes any smaller positive completion at that excess whatsoever. The more easily applied bound Q≤σ(h)/E suffices. In the E=2 case h≥σ(Q) implies that bound immediately from σ(h)=2(hQ+1)/σ(Q). Thus replacing an entire small complementary block Q while retaining the excess cannot force a descent at these larger h. These exact obstructions show why the initial-excess exchange has intrinsically limited scope.
