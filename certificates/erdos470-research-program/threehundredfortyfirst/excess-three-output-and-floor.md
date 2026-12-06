# Excess three: output characters and an exact all-rank floor

**Theorem.** No odd weird number of exact excess three is at most \(6\cdot10^{43}\). The result has no cap on the number of prime bases, their sizes or exponents beyond this explicit size bound. Independently of size, a dominant full prime-power divisor of an odd weird number of excess three has base 1 modulo 24 and height 4 modulo 24.

## Exact characterization and height constraints

For odd \(N>3\) with \(\sigma(N)=2N+3\), the only possible distinct odd coins summing to three are the singleton \(\{3\}\). Such a solution is weird exactly when \(3\nmid N\). Since the divisor sum is odd, every full prime exponent is even, and \(N=h^2\). Thus \(3\nmid\sigma(N)\) in the weird case: modulo three, \(2h^2+3\equiv2\).

Let \(r\) be a divisor-sum prime. Then \(r\ne2,3\), and multiplying the relation \(2h^2+3\equiv0\pmod r\) by 2 gives \((2h)^2\equiv-6\pmod r\). Quadratic reciprocity gives precisely the splitting residues 1, 5, 7 and 11 modulo 24. In particular any local sum \(\sigma(p^e)\), or the divisor sum of any unitary prefix, has all its factors in this set and is itself in the same set modulo 24. For even \(e\),
\[
 \sigma(p^e)\equiv1+(e/2)(1+p)\pmod8,qquad
 \sigma(p^e)\equiv
 \begin{cases}e+1,&p\equiv1\pmod3,\\1,&p\equiv-1\pmod3.\end{cases}
\]
The second congruence also says there are an odd number of inputs \(p\equiv1\pmod3\) at heights \(e\equiv4\pmod6\), in order to produce \(\sigma(N)\equiv2\pmod3\).

For dominance write \(Q=p^a\parallel N\), \(M=N/Q<Q\), \(F=\sigma(Q)\), and use [the exact normalized identities](../threehundredthirtysixth/general-block-dyadic-floor.md). The coefficient \(C\) is positive and odd because \(M\) is square. If \(C\ge3\), then \(M=(FC-3p)/2\ge 3(F-p)/2>Q\), as \(a\ge2\). Therefore \(C=1\), \(F=2M+3p\), and \(2M\equiv1\pmod p\). Since \(M\) is square, \((2/p)=1\). If \(p\equiv7\pmod8\), then \(F\equiv1\pmod8\) whereas \(2M+3p\equiv7\pmod8\), which is impossible. So \(p\equiv1\pmod8\) and \(a\equiv4\pmod8\). A base 17 modulo 24 would then give \(F\equiv13\pmod{24}\), disallowed. At \(p\equiv1\pmod{24}\) the three possibilities \(a\equiv4,12,20\pmod{24}\) give \(F\equiv5,13,21\) respectively; only the first splits and avoids 3. This proves the stated dominance restriction.

## Weighted ordinary prime-block minimum

A limiting saturation with the smallest possible bases 5 and above shows that any eligible integer with at most six distinct bases has index at most \(323323/165888\). In particular any solution needs at least seven bases. The local modulo-24 table and 47 extra certified nonsplitting output primes up to 503 give exact lower heights for every ordinary input prime \(p<10001\). Test all even heights through 60 by the geometric sum, and use 62 as a safe lower bound if none passes. The associated costs are \(p^{e_{\min}(p)}\). The seventh least computed cost is below \(10001^2\), so no untested prime can enter this least-seven list. Its product is exactly
\[
        C_7=620940722089805963211025.
\]
This is a lower bound on any seven selected blocks satisfying the local conditions, including proper unitary-prefix blocks. [The arithmetic replay](excess-three-character.py) checks the residue table, literal sums against modular powers and the limiting index comparisons used here. A further marked-block condition gives \(N\ge798823835124856903530025\) before enumeration, but the shell below uses the weaker ordinary bound \(C_7\), which does not require mark parity.

## Exact finite coverage through \(6\cdot10^{43}\)

Set \(B=6\cdot10^{43}\), \(P=100000\). If there are at least two bases at or above \(P\), put all their full blocks in \(L\) and write \(N=AL\). Then \(A\le B/P^4=6\cdot10^{23}<C_7\), since every outside block has height at least two. At most four outside bases fit in \(B\). Therefore abundance gives
\[
          I(A)>2(1-1/P)^4>323323/165888 .
\]
Thus \(A\) must itself contain at least seven bases, a contradiction to \(A<C_7\) and inheritance of the output conditions. This covers every many-outside pattern without enumerating its large primes.

For at most one outside base, the largest base is solved exactly and all earlier bases are within the finite sieve. Any proper divisor of an actual candidate is deficient. For an immediate predecessor use \(3=p E(N/p)+\sigma(H)\) with \(p\ge5\), \(H=N/p^a\). The predecessor cannot be abundant, and if perfect would require \(\sigma(H)=3\), impossible for odd \(H\). The general assertion follows by monotonicity. Every unitary prefix \(A\) has \(\gcd(A,\sigma(A))=1\), since the common factor divides 3 and \(3\nmid A\).

Each recursive prefix enumerates increasing bases at even heights, screens the inherited output restrictions and reserves enough room for another squared base. For any remaining distinct count, the smallest eligible bases squared minimize the price in the remaining budget, and their limiting abundancy factors maximize the index. This gives the exact suffix prune. At the last base put \(d=2A-\sigma(A)\), \(\ell=2A-dp\). The necessary equations for its even exponent \(a\ge2\) are
\[
 \ell p^a=\sigma(A)+3(p-1),\qquad
 \ell(1+p+\cdots+p^{a-1})=d+3 .
\]
Hence \(0<\ell<d\) because the geometric sum is at least six, and the only possible base is \(p=\lfloor2A/d\rfloor\). The required power is obtained by exact division, with no prime cutoff on this last base. A pure-power divisibility test and final exact equation are enough. There was no formal terminal at all.

The [native replay](e3-exact.cpp) and [independent Python replay](independent-e3-replay.py) agree on every aggregate count: 259 native-scale nodes, 36 gcd cuts, 185 saturation breaks, no terminal or candidate. The independent script derives the shell weights separately, evaluates local residues by a separate implementation and certifies a positive general terminal-inversion control. The smaller exact windows and their simpler many-outside cutoffs are also recorded. Team Nonexistence separately audited the arithmetic, split, terminal inverse and cutoff proof.

## Reproduce

```sh
python -B excess-three-character.py
g++ -O3 -std=c++20 e3-exact.cpp -lgmpxx -lgmp -o /tmp/erdos470-exact-e3
/tmp/erdos470-exact-e3 60000000000000000000000000000000000000000000 100000
python -B independent-e3-replay.py
```

The director derived and computed the exact E3 scope. Team Nonexistence independently audited the unrestricted local and dominance statements and the finite shell and inverse. This does not exclude odd weird numbers at other excesses or all sizes.
