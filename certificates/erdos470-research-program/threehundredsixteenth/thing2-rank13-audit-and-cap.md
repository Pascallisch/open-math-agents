# Rank-thirteen coverage, seed balance, and an exact singleton cutoff

All results in this note start from the established odd weird rank-thirteen \(1365\)-multiple reduction, with a nine-prime exact-deficiency-six core
\[
    H=105\cdot13^{2b}\prod_{i=1}^5 p_i^{e_i},\qquad
    101\le p_1<\cdots<p_5,\quad p_1\le211,
\]
and \(b\ge1\). The local conductor observation below has the separately stated wider scope.

## The returned height calculation and review boundary

Thing 2's [result at b31b4e9e](https://github.com/Pascallisch/open-math-agents/commit/b31b4e9e4db2e08bde231f51d3e8da94359b1244) follows the six archive commits ending at ca45abde. Team Existence independently checked the Git blob identities and safely decoded the archive as data. The seven production arithmetic modules are byte-identical to the prior height archive; the new plan and set of receipts are genuinely new. The independently adapted ordered-block checker reconstructs all 482 patterns, covers all 753 windows, checks each zero-hit receipt, and matches the six counters:
\[
 40{,}145{,}336;\quad3{,}407{,}677{,}413;\quad4{,}386{,}938;\quad
 1{,}594{,}299{,}848;\quad230{,}712;\quad537{,}558.
\]
This verifies the exact plan, endpoint arithmetic and receipts, not a second complete traversal of those windows. The reported result is \(H>3\cdot10^{32}\). In fact \(16\mid \sigma(H)=2H-6\) gives \(H\equiv3\bmod8\); the strict height inequality thus implies \(H\ge3\cdot10^{32}+3\). The previously verified implication \(N>2H^2(H-2)^3\) then gives \(N>4.86\cdot10^{162}\) with strict margin, within this rank and support only.

## The two structural returns

[Odd orders](https://github.com/Pascallisch/open-math-agents/commit/583f2ddab6ff431aee6a9fd37a3475a12b18422f): for an odd exact-deficit-six \(H\) with \(5,7\) at odd heights, any marked \(q\ne5,7\) leaves \(35\) in the squarefree representative of its complementary square-class after multiplying by 3. An exceptional odd order must be divisible by that class's positive fundamental discriminant, by the earlier R307 conductor test. If the representative is just \(35\), its discriminant is \(140\) and no odd order is exceptional. Otherwise it has at least three prime factors. For the stated rank-thirteen core, its squarefree kernel is \(105V\) with \(V\equiv3\bmod8\). If the marked height is even, the complementary representative after multiplying by 3 is \(35V\), its own conductor, of size at least \(35\cdot107=3745\) (or it contains two or more fresh primes in \(V\)). If the marked height is odd at a fresh \(q\), the representative is \(35(V/q)\), and an odd conductor is possible only when \(V/q\equiv3\bmod4\), forcing that odd conductor to be at least \(35\cdot103=3605\). This proves the two strict numerical order ranges, without uniformizing one-character sieve constants over different kernels.

[Block balance](https://github.com/Pascallisch/open-math-agents/commit/56ce136d120440907acaecea84b15bea7b7f808b) and [seed sharpening](https://github.com/Pascallisch/open-math-agents/commit/727efe71a77a1f895af01ffcb5f3ea9ea1c057b1): upon removing a complete \(q^a\) block with \(q\nmid105\), set \(M=H/q^a\), \(d=2M-\sigma(M)>0\), \(j=2M-qd\ne0\). Since \(105\) is unitary in \(M\), \(6\mid d,j\), and \(jP_{a-1}(q)=d-6\) gives \(d\ge12\), \(j>0\). Also \(j=q\sigma(M)-2M(q-1)\), so
\[
 g(q)=3\cdot2^{\min(6,1+v_2(q-1))}\mid j.
\]
Using \(j q^a=2M-d-6(q-1)\) gives \(2M\ge g(q)q^a+6(q+1)\). In particular for \(q=13\), \(M\ge12\cdot13^{2b}+42\). If any of the five fresh singleton primes is \(2\bmod 3\), \(\sigma(M)\) is divisible by 9, hence \(72\mid j\) and the factor 12 improves to 36. The integer products and next-prime cutoffs 1093, 1291 and 1483 in the original returns were independently recomputed. The following restricted arithmetic check supersedes those numerical bounds.

## Independent new closure through 4363 when all fresh heights are one

Assume all five fresh heights equal one and \(p_5\le4363\). The four largest available primes up to this cutoff are \(4339,4349,4357,4363\). Therefore
\[
 M\le U=105\cdot211\cdot4339\cdot4349\cdot4357\cdot4363
     =7{,}947{,}372{,}789{,}955{,}306{,}155 .
\]
Since \(U<12\cdot13^{16}+42\) while \(U\cdot13^{12}<3\cdot10^{32}\), necessarily \(b=7\).

We enumerate the admissible first four fresh primes and recover, rather than scan, the fifth. For \(X=105\,13^{14}p_1p_2p_3p_4\), the last-block identity is
\[
                    p_5=\frac{\sigma(X)+6}{2X-\sigma(X)} .
\]
The denominator must be positive, and the inverse must be an integer prime larger than \(p_4\), at most \(4363\), yielding \(H>3\cdot10^{32}\).

The exact replay uses two conservative prefix checks. With prefix \(Y\) and \(r\) fresh singleton bases remaining, all between a lower bound \(t\) and \(s=4363\), one has \(Yt^r\le H\le Ys^r\). It can reject \(Ys^r\le3\cdot10^{32}\). Also \(I(Y)(1+1/s)^r\le I(H)\le I(Y)(1+1/t)^r\) and \(2-6/(Yt^r)\le I(H)<2\). Thus it can reject \(\sigma(Y)(t+1)^r+6<2Yt^r\) or \(\sigma(Y)(s+1)^r\ge2Ys^r\), with exact integer arithmetic throughout. The C++ replay visits 60,685,003 length-four prefixes and tests 7,911,296 exact inverses after pruning, with zero candidates. The mathematical bounds and inverse were independently audited by Team Nonexistence. These are new exact inverse tests, separate from the underlying height traversal.

Thus **in this all-singleton subcase the largest fresh prime must exceed 4363**. The test does not say that this subcase cannot occur with larger primes, nor does it exclude other exponent patterns. The C44 square-core work is a separate excess-six lane.
