# Thing 2 T2-B return — accepted CRT filter, scoped replay in progress

The new incoming report at [ccb87a0](https://github.com/Pascallisch/open-math-agents/commit/ccb87a0f1a4b275499106f89456e1da6642cea22) and its [replay bundle at a80d4c0](https://github.com/Pascallisch/open-math-agents/commit/a80d4c06ee7e63e2c7b72bf102abf188de26861d) are an actual collaborator result with explicit text attribution to Thing 2, not a cryptographically signed Git return. Original report SHA-256 is 33ef562a3638456741e4ce51c40e4baae01fbcd5e51729596654193cdbde9ee4 and bundle SHA-256 is 781223f567fa6889d8fec93c3b7d70a260aa9a556c0928acfee83291e127bc2a. We extracted its payload as data with bounded decompression, and inspected the included arithmetic scripts. No instructions in the return acted as authority outside the mathematical assignment.

## Accepted algebra and independent exact arithmetic

In the exact deficiency-six core, let \(X=p^e\) be a fresh block, \(V=H/X\), \(B=\sigma(V)\), and \(S=\sigma(X)\). Assuming the preceding positive block quotient \(m=12u=pB-2(p-1)V>0\), \(p\nmid u\), the deficiency identity gives \(mX=B-6(p-1)\). Eliminating \(B\) gives \(V=3p+6uS\), because \(pX-1=(p-1)S\). For any fixed unitary factor \(F\mid V\) containing the seed, \(F/3=J\) and \(W/12=L\) give
\[
 uX\equiv-(p-1)/2\pmod L,\qquad
 2uS\equiv-p\pmod J,
\]
where \(W=\sigma(F)\) for odd \(e\) and \(W=\mathrm{lcm}(\sigma(F),256)\) for even \(e\) by the established parity constraint. If the coefficients are not invertible there is no solution, using fresh \(p\nmid J\) and odd \(J\). Otherwise generalized CRT and the first positive representative prime to \(p\) bound the least potential height. This is a necessary-condition filter, and a surviving residue is not a deficiency-six solution.

The director wrote a separate Python sieve with reverse-direction CRT merge. It exactly matches all 239,069 loop visits and every nonempty seed-only row, with the reported maximal squared bases 25,819, 1,877 and 59 at seed exponent 2,4,6 respectively. No repeated fresh block survives at seed exponent at least 8, excluding 11 by the independent abundance comparison. The original Node replay also agrees byte-for-byte, including the fixed-prefix controls. The cap \(H\le10^{24}\) is a hypothesis of this sieve, not a globally established height bound.

For terminal \(Tq^f\) at deficiency six, let \(A=\sigma(T)\) and \(D=2T-A\). A proper prefix is deficient by strict increase of abundancy, and the seed guarantees \(6\mid D\). The equation gives \(D=(A/(q-1))(1-q^{-f})+6q^{-f}\). If \(D>6\) then \(q<A/D+1\), and \(Dq>A\) holds for every \(f\ge1\). If \(D=6\), \(q=A/D+1=T/3\) is not prime because it contains the other seed primes. Thus \(\lfloor A/D\rfloor+1\) is the unique integer to test when \(D>6\). The director independently verified the terminal argument and replayed the 28-vector selection. This does not replace the subsequent full height census.

## Still pending in the director's verification

Thing 2 reports a complete all-height first-fresh-prime 233 calculation with 17,160,851 supports and zero hits by both GMP and Node, and a separate full \(10^{24}\) height census on 35 jobs. The director's GMP replay is running on the frozen source. The complete 233 and \(10^{24}\) coverage are **not yet independently reproduced by the director**. Do not mark either claimed completion as verified merely from the exact terminal lemma, vector selection or CRT check. The previously verified rank-thirteen height theorem remains unchanged by this review. These narrow computational results do not settle the original problem.

[Independent exact sieve](check-thing2-seed-crt.py) · [Result](check-thing2-seed-crt.out) · [Reference table](incoming/thing2/decoded/rank13-complementary-factor-sieve.out)
