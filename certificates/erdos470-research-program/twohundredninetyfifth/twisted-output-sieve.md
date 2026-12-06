# The global cyclotomic sieve at arbitrary fixed excess

Let \(N=Uq^a\) be odd, with fresh prime \(q\), odd height \(a\), and the exact equation \(\sigma(N)=2N+2e\), where \(e\ge1\). Write \(U=KZ^2\) with the odd squarefree kernel \(K\), \(L=a+1\), and \(P=1+q+\cdots+q^a\). All other prime powers and their number are unrestricted. The exact identity
\[
          P/2\mid U+e q
\]
follows by multiplying \(\sigma(U)(P/2)=Uq^a+e\) by \(q\) and reducing, as in the [excess-two sieve](../twohundredninetyfourth/cyclotomic-output-sieve.md). Put \(\xi=eK\). If an odd prime \(\ell\nmid 2eK\) sees \(q\) of exact order \(d>1\) dividing \(L\), then \(\ell\mid P/2\), so
\[
 \left(\frac{-\xi}{\ell}\right)=\left(\frac q\ell\right)
                           =(-1)^{(\ell-1)/d}.                         \tag{1}
\]
For the first equality use \(KZ^2\equiv-eq\bmod\ell\), divide by \(K\) and take the quadratic character (the character of \(K^{-1}\) is that of \(K\)). For the second, every element of the indicated exact order is an odd power of a generator of the \(d\)-subgroup when \(d\) is even. When \(d\) is odd the order is odd and the right side is always \(+1\). Thus the sign test is shared by the entire order-\(d\) class and changes with the *actual output prime*, not with a chosen fixed input congruence.

## Exact dimension of each order restriction

For a nonzero signed integer \(u\) let \(f(u)\) be the absolute discriminant of the field of its rational square class, with \(f(u)=1\) for the square class 1. This is the conductor of the primitive associated quadratic character. On the reduced progression subgroup \(\ell\equiv1\bmod d\) the right side of (1) is a character: it is trivial for odd \(d\), and when \(d\) is even its multiplicativity follows by multiplying \(1+di\) and \(1+dj\) modulo \(2d\). The mismatch in (1) is therefore either absent on this subgroup, or occurs on exactly half of its reduced classes in a common modulus. The latter costs exactly \(1/2\) of a sieve dimension: the subgroup has prime density \(1/\varphi(d)\), and there are \(\varphi(d)\) distinct forbidden input residues on every prime in the mismatch half.

The zero-cost conditions are precisely
\[
\begin{array}{c|c}
 \text{order }d & \text{condition for zero cost}\\ \hline
 d\text{ odd} & f(-\xi)\mid d\\
 v_2(d)=1 & f(\xi)\mid d\\
 v_2(d)=2 & f(-2\xi)\mid d\\
 v_2(d)\ge3 & \text{never}.
\end{array}
\]
Indeed in the first three rows the right side on the subgroup is respectively \(1,\chi_{-4},\chi_8\). Multiplying by \(\chi_{-\xi}\) gives \(\chi_{-\xi},\chi_\xi,\chi_{-2\xi}\). Triviality on that kernel subgroup is exactly factoring through the reduced residue group modulo \(d\), equivalent to the corresponding conductor dividing \(d\). In the fourth row, \(\lvert\Delta(-\xi)\rvert\) has 2-part at most \(8\). The unit residue \(1+\operatorname{lcm}(d,f(-\xi))\) modulo a common modulus is 1 modulo \(d\) and \(f(-\xi)\) but is not 1 modulo \(2d\). Thus the right side is nontrivial on a kernel where the left side is trivial, so a mismatch certainly occurs.

## Uniform in the unfixed heights and even support, not in the excess or kernel

For any fixed divisor \(L_0\mid L\), let \(b(L_0,\xi)\) be the number of orders \(d>1\) dividing \(L_0\) with a nonzero cost in the table. For fixed \(e,K,L_0\) the allowable prime bases up to \(X\) number at most
\[
             O_{e,K,L_0}\!\left(\frac{X}{(\log X)^{1+b(L_0,\xi)/2}}\right).
\]
Indeed the forbidden exact-order residue sets are disjoint, so their dimensions add. Include the residue zero for primeness and apply the same upper-bound Selberg estimate of R294; finitely many excluded primes \(\ell\mid2eK\) do not affect the exponent. This only uses the fixed divisor \(L_0\), not a bound on \(L\), and gives no estimate uniform in varying \(e,K\).

In particular \(d=2\) contributes unless \(\xi\) is a square, and \(d=4\) contributes unless \(\xi\) is twice a square. Thus at every fixed \(e,K\), for \(4\mid a+1\) there is a uniform exponent at least \(3/2\); if \(\xi\) is neither class, the exponent is at least 2. Even without \(4\mid a+1\), \(d=2\) alone gives the \(3/2\) exponent whenever \(\xi\) is not a square. This follows without fixing the even prime support or the other exponent heights. In particular for the sole odd block \(K=1\), this gives an arbitrary fixed even-excess extension of the exact excess-two result.

There is also a useful multiple-odd-block form. For an actual \(N\), let \(T\) be the product of every odd-height base. For block \(q_i\), its remaining kernel is \(K_i=T/q_i\). These kernels are distinct odd squarefree integers. The exceptional cases \(eK_i\) square or twice a square correspond respectively to \(K_i=\operatorname{sf}(e)\) or \(K_i=\operatorname{sf}(2e)\), where \(\operatorname{sf}\) denotes the squarefree kernel. Those two integers have opposite parity. Hence **at most one odd-height block** can fail to obtain either of the contributions \(d=2,4\) when the indicated order divides its successor height. This is an exact support restriction and a conditional sieve exponent 2 for each nonexceptional block with \(4\mid a_i+1\), holding \(e,K_i\) fixed. It does **not** permit multiplying the conditional counts for the different blocks, nor give a joint estimate uniform in all the other odd-height bases.

Nothing here assumes primitivity or a bound on rank. The result is a global arithmetic restriction necessary for a candidate, and does not show that every compatible prime base leads to a solution. Director derivation, independently checked by Team Nonexistence. [Exact residue and conductor tests](check-twisted-output.py).

## Odd excess and the single formula for all exact excesses

For any exact positive integer excess \(E\), the unhalved identity gives \(P\mid 2U+E q\). For \(\ell\nmid2EK\) the same argument therefore uses \(\xi=2EK\); for \(E=2e\) this is the preceding square class \(eK\). If \(E\) is odd, then \(\sigma(N)\) is odd, so \(N\) is a square. Every height \(a\) is even, \(K=1\), and \(L=a+1\) is odd. The discriminant of the square class \(-2E\) has 2-part eight, and cannot divide any odd order \(d>1\). Thus **every** nontrivial divisor \(d\) of a fixed odd successor divisor \(L_0\mid a+1\) contributes \(1/2\). This gives the sieve exponent \(1+(\tau(L_0)-1)/2\) with constants depending on the fixed \(E,L_0\), without a bound on total rank. Here \(\tau\) counts positive divisors. This covers, for example, every even height \(a\) with \(3\mid a+1\) at fixed odd excess. It does not claim a uniform gain for all possible \(L_0\) that might vary with the candidate.
