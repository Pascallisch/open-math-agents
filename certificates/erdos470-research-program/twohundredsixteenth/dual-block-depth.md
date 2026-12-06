# Dual repunit blocks force high output valuations

Suppose an odd integer has exactly two odd prime outputs \(A<B\) in its divisor sum, with \(A>313\). A dual prime-successor even block here means an exact \(p^{m-1}\) with \(p\le100000\), \(m\) an odd prime, and \(R_m(p)=A^aB^b\) with both outputs primitive and \(a,b>0\). Write \(d\) for the number of these blocks. No bound on the total rank or other exponents is imposed.

Claude Duet's [signed checkpoint 33](https://github.com/Pascallisch/open-math-agents/commit/153d59957f8d2da61c49cd21dc656db151f78a80) proves that the vectors \((a,b)\) are primitive and pairwise distinct: the cited small positive-base Nagell–Ljunggren theorem rules out perfect powers, and small-base Goormaghtigh rules out equal repunits at distinct odd bases. The exception \(R_5(3)=11^2\) does not meet the output hypothesis. The precise published sources and other exceptions are recorded in [R202](../twohundredsecond/duet-repunit-corrected.md).

This yields simultaneous depth and mass constraints. Define \(\Phi(K)=\sum_{j=1}^K\varphi(j)\). The primitive positive vectors with max-coordinate at most \(K\) number \(2\Phi(K)-1\), by counting the two sides of each square shell and counting \((1,1)\) once. Thus at least \(d-(2\Phi(K)-1)\) blocks have an output power at least \(K+1\). For the total valuation, sort by \(a+b\): exactly \(\varphi(n)\) primitive vectors have sum \(n\). If \(T\) is the least integer with \(\sum_{n=2}^T\varphi(n)\ge d>0\), then

\[
v_A(\sigma(N))+v_B(\sigma(N))\ ≥\ 
\sum_{n=2}^{T-1}n\varphi(n)+T\left(d-\sum_{n=2}^{T-1}\varphi(n)\right).
\]

For \(d=0\) use the bound zero. If there are \(s\ge3\) small even blocks overall, [R212](../twohundredtwelfth/ramified-small-rank.md#another-consequence-at-arbitrary-rank) guarantees \(d\ge s-2\), even allowing one square successor. For \(K=1\) this recovers at least \(s-3\) blocks with a squared output, and for \(K=2\) it gives at least \(s-5\) with a cubed output.

**A per-successor capacity bound.** Every dual successor \(m\) divides \(\gcd(A-1,B-1)\). A primitive \(m\)-th root modulo either output has a unique lift to a root modulo its square because \(m\) and the root are units there. As \(A^2,B^2>100000\), each such residue contains at most one allowed base. At fixed \(m\) there are therefore at most \(2(m-1)\) dual blocks with a squared output, and at most one more with vector \((1,1)\). Independently the pair of ordinary root residues gives \((m-1)^2\) possibilities and CRT places at most one allowed base in each, since \(AB\ge317\cdot331>100000\). The exact count \(d_m\) at length \(m\) consequently satisfies

\[
d_m\le\min\{(m-1)^2,\,2m-1\}.
\]

These are upper constraints on possible blocks, not existence claims. For any supplied output pair, factoring its common predecessor gcd and combining these bounds with the valuation inequalities gives an exact necessary test without looping over unbounded exponents. It does not eliminate the unbounded possible output pairs. Director derivation of the valuation and lifting consequences, Team Nonexistence's independent audit and CRT sharpening, and Duet's primitive distinct vectors and calculations are separate contributions.

## Two independently reproduced bounded windows

- For every odd prime base \(p\le15991\) and \(m\in\{3,5,7\}\), [exact factor replay](replay-short-dual.py) finds 92, 229 and 338 dual blocks respectively. It verifies every factor certificate, using deterministic 64-bit primality tests and complete predecessor-factoring witnesses for larger factors. All 659 output pairs are distinct, and all the exponent vectors are \((1,1)\). [Replay output](short-dual-replay.out)
- For \(p\le15991\), odd prime \(m\le97\), and \(313<\ell\le20000000\) prime, the [independent C++ replay](replay-squared-outputs.cpp) works modulo \(\ell\) first. It tests each small root directly for \(\ell>15991\); otherwise \(r^\ell\bmod\ell^2\) produces the unique lifted root. It confirms 1,999,307 eligible prime-output/length pairs and 23 hits. At each hit the valuation is exactly two. The [independent cofactor checker](replay-cofactors.py) proves compositeness with a Fermat witness and rules out any proper power by integer root comparisons. Thus none can give a dual block. [Root output](squared-replay.out) · [Cofactor certificates](cofactor-replay.out)

All seven signed artifact hashes replayed. In an all-dual three-block configuration satisfying the base cutoff, at least two blocks must have either a length above 97 or a squared output above 20,000,000. Two dual and one pure similarly require at least one such block. In every case, there is at most one dual block with length 3, 5 or 7 in the 15,991-base window. These statements do not exclude three-dual configurations at arbitrary length or base.
