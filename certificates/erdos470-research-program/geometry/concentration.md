# When one prime power accounts for most of the divisor sum

Let N be an odd squarefree solution of σ(N)=2(N+1). Put M=N+1 and k=ω(N), the number of distinct prime divisors of N. Let P be the largest of the prime powers s^vₛ(M) exactly dividing M. The following bounds have no fixed limit on k, N or P.

* If every p+1 with p|N is multiplicatively independent of M, then M/P>M^(1/(4k)).
* If one p+1 is multiplicatively dependent on M and M has an odd prime factor, then M/P>M^(1/(16(k−1))). At most one such p can occur.

For a prime s|M write xₛ=vₛ(M) log s, L=log M, and J=log(M/P). Put D=∑ₛ<ₜ xₛxₜ. Every pair in D has at least one entry among the weights contributing to J, hence D≤LJ. Since x₂≥log 2, also (log 2)∑ₛ odd xₛ≤D. The [height inequality](total-output-heights.md) therefore gives ∑log²(p+1)≤4LJ over independent bases p. In this squarefree case the gcd in that inequality is exactly p.

In the first case ∑log(p+1)=log(2M). Cauchy–Schwarz gives 4kLJ≥log²(2M)>L². In the second case write M=Bʲ and p+1=Bⁱ for an integer B>2. If i>1, then B−1 and (Bⁱ−1)/(B−1) are nontrivial factors of p. Hence p+1=B and M=(p+1)ʲ. The same argument using the common maximal primitive base of M gives uniqueness. Since N is abundant it has another prime base, so j≥2. Removing the one dependent factor leaves ∑log(p+1)≥L/2+log 2. Applying Cauchy–Schwarz to the k−1 other factors yields the second strict bound. The case where M is a power of two is already excluded by the Mersenne-base index bound. [Single-output classification](../one-output/blocks.md)

There is also an unrestricted corollary for positive excess E=σ(N)−2N greater than two and coprime to odd N. Put V=σ(N)/E, xₛ=vₛ(V) log s and Sₛ=vₛ(σ(N)) log s. Then

    (log N)² / ∑_{pᵉ∥N}e²  <  (4/3)[ (∑ₛ |xₛ|) log σ(N) − ∑ₛ |xₛ|Sₛ ].

Indeed E does not divide 2N, so V is nonintegral and all its divisor-sum blocks are independent of it. Since each p|N is coprime to E, the block gcd in the height theorem is divisible by p. Now apply Cauchy–Schwarz to log N=∑e log p and use log p<log(p+1). No squarefreeness or rank bound is needed in this last corollary. These are necessary arithmetic conditions. No contradiction for every odd weird number is known from them.

The director derived the concentration bounds from the joint height theorem of Team Nonexistence and the director.
