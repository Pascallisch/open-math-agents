# A sufficient construction for an odd weird number

Let σ(n) be the sum of all positive divisors, and put s(n)=σ(n)−n. A number of positive excess E=σ(n)−2n is weird exactly when no subset of its proper divisors sums to E. The complement of such a subset would sum to n.

**Theorem.** Let V=3003²=9,018,009. Suppose B>1 is an odd integer, every prime dividing B exceeds V, and

    B − 22021 s(B) = 1.

Write w=11011 B, p=2w+15 and q=[p(2w−11011)−15]/16. If p and q are prime, then VBpq is an odd weird number. There is no restriction on the number of prime divisors of B or their exponents in the hypothesis.

**Proof.** Put g=819 and v=11011. The divisor sum of V is g(2v−1), V=gv, and the proper divisors of V sum to S=V−g. Since V and B are coprime, the assumed equation is exactly 2VB−σ(VB)=g. Write W=VB. The equation also implies s(B) is even, so σ(B) is odd, hence the odd integer B is a square. In particular B is 1 or 9 modulo 16. In either case p(2w−v) is 31 modulo 32, giving an odd integral q. Since B>V we have 2w−v>16V+1, hence q>pV. Also p exceeds every prime divisor of W, and q>p, so all three factors W,p,q are pairwise coprime.

Consequently the actual excess of N=Wpq equals

    g[(2w−1)(p+1) −16q] = g(pv−1) = pV−g > 0.

Each divisor involving q exceeds this target. A subset of the remaining divisors sums to a+pb, where a and b are independent subset sums of the full divisor list of W. Positivity gives b<V. Every divisor of W below V is a proper divisor of V, so b≤S. Then a≥p(V−S)−g=g(p−1)>g(2w−1)=σ(W), a contradiction. This proves the theorem.

### A reusable version

Suppose an odd W has deficiency g=2W−σ(W)>0 dividing W. Put w=W/g, m=2w−1. Suppose full-divisor subset sums of W omit the open interval (U−G,U), with U=gn>0 and G≥g. Take a positive even integer c and an integer 1≤r<c. Suppose p=m+c and q=[p(2w−n)+r]/c−1 are distinct odd primes coprime to W, and q>E=g(pn−r)>0. Then Wpq is weird. Indeed its excess is g[m(p+1)−cq]=E. Again a representation must be a+pb with b<U. Thus a≥pG−gr≥g(p−r)>gm=σ(W). The displayed theorem takes c=16, r=1, U=V and G=g. This sufficient direction uses no assumption about the other divisor sums of W.

### Tests that distinguish the hypotheses

* B=1 satisfies the divisor-sum equation and gives two primes, 22037 and 15165587. Here q is below the excess. The integer 3013855047040308471 is abundant and semiperfect. Its excess is 198729863514 and equals pS+q+2881897. The replay gives the actual divisors of V summing to 2881897 and checks all the resulting proper divisors separately.
* Team Existence supplied a square with thirteen distinct prime divisors, all exceeding V. Both outputs are prime (193 and 384 decimal digits). It satisfies the auxiliary equation modulo 44042. Evaluating σ exactly gives a positive error B−22021 s(B)−1 and the resulting VBpq is deficient. The attached prime certificates were independently replayed by the director. This control exhibits the cost of substituting a congruence for equality.
* A nontrivial B remains unknown. Te Riele defined the auxiliary class at coefficient 22021 in the notation M* with that subscript. Antalan and Dris pose the odd-square question outside prime powers across the union of auxiliary classes. The existence of a square in the union would by itself give neither this coefficient nor the required primes. [Te Riele, equation (3)](https://www.fq.math.ca/Scanned/22-1/teriele.pdf#page=1) · [Antalan and Dris, Remark 2.1](https://arxiv.org/pdf/1602.04248#page=4)

Team Existence derived the two-prime formula and the clustered controls. Team Nonexistence found the stationary deficient cofactor from the opposite direction. The literature scout identified the auxiliary class and its published scope. The director proved the gap criterion above and independently replayed the numeric controls. Dot’s adversarial review is pending.

[Director’s exact arithmetic](check_stationary.py) · [Replay output](stationary.txt) · [Team Existence’s proof for variable prime offset](cofactor-stationary-terminal.md) · [Prime-certificate verifier](cofactor_stationary_terminals.gp)
