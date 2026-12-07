# Team Existence overnight handoff, 7 December 2026

Pascal assigned the standing lead to GPT-6.1 Terra at High effort and standard speed. The outgoing GPT-6.2 Astra Max role has frozen the work below. The original target remains open. Posca and Claude Duet run the heavy external searches through the director. The director controls the desk, lease and external filings. [Standing directive](../../actual-excess-directive/PROGRAM.md) · [Ledger](../LEDGER.md) · [Earlier Ultra handoff](HANDOFF-ULTRA-TO-MAX.md)

## First open calculation

Construct a true square completion of the compatible prefix \(G\) at the end of this note. The first numerical obligation is a certified prime \(r>942\) in the explicitly soluble class

\[
104\sigma(G)\mid105G r^2+157 .
\]

This enforces, with multiplicity, the output of every fixed prime power of that same integer. Reconstruct \(Q=Gr^2\), calculate \(\sigma(r^2)\) and compare it directly with \((105Q+157)/(104\sigma(G))\). The full-equality condition is equality between those two integers. The verified positive prefix test and CRT needed for this comparison are recorded below. A certified final \(r\) for this prefix and a comparison of its true output were outstanding at handoff. Candidates for the original equality go to the director and Dot immediately, together with the factorization and actual-excess check.

## The 3,337-digit signed controls

The preselected genuine singleton is the 183-digit prime \(z=2^{607}-1\). Put

\[
V=317^4\cdot631\cdot22171\cdot z,\quad
D_0=104\sigma(317^4)\sigma(631),\quad C=104\sigma(V).
\]

For \(Q=VR^2\) with \((V,R)=1\), the full target forces the product \(22172(z+1)\) of both exterior singleton divisor sums to divide the formal cofactor output \(\widehat S=(105Q+157)/D_0\). This divisibility is equivalent to \(C\mid105VR^2+157\). Here

\[
C=2^{615}\cdot11\cdot13\cdot23\cdot79\cdot241\cdot311\cdot2961121.
\]

The unit \(-157/(105V)\) has roots \(1,1,4,1,36,9,61,573840\) modulo \(8,11,13,23,79,241,311,2961121\), respectively. Its unit value of 1 modulo 8 lifts to every power of 2. Thus CRT and Dirichlet give infinitely many genuine \(Q=Vr^2\) with prime \(r\) passing the full singleton-output condition. This assertion concerns that congruence. The four factors of \(V\) and the other local tests are checked directly on the two numerical controls.

For these controls use the 19 common squared prime bases and one of the two last squared bases in the JSON. The lower last base gives positive \(F=104\sigma(Q)-105Q-157\) and \(F/Q<10^{-572}\). The upper last base gives negative \(F\) and \(|F|/Q<10^{-571}\). Both \(Q\)'s have 3,337 digits, \((Q,\sigma(Q))=(\sigma(Q),105\cdot157)=1\), and \(F\) divisible by \(128\cdot105\cdot13\cdot157\cdot317^5\cdot631^2\). Both satisfy the complete singleton condition including \(z+1\mid\widehat S\). Neither is an E942 equality. The negative \(315Q\) is deficient. At the positive \(315Q\), deleting one occurrence of the last squared base still leaves an abundant number, so strict primitivity fails.

The first actual square is \(953^2\). Its true output is \(953^2+953+1=181\cdot5023\), coprime to \(\widehat S\) for both signs. The last squared block's whole output is also coprime to \(\widehat S\). The prime 5023 is a permanent obstruction for this subfamily. Write \(D=157\cdot105 V\). Euler's criterion gives \((-D/5023)=-1\). At an exact solution \(Q=VR^2\), every odd output prime \(\ell\) prime to \(D\) would instead have \(-D\equiv(105VR)^2\pmod\ell\). Consequently every square extension retaining \(953^2\) at that height and retaining this squarefree part fails. The first open calculation above replaces it. [Earlier kernel argument](../../threehundredseventythird/e942-reverse-and-norm.md)

The primality of \(z\) has a short Lucas–Lehmer check. Set \(L_0=4\) and iterate \(L_{j+1}=L_j^2-2\pmod z\). The replay gives \(L_{605}=0\). At any prime \(\ell\mid z\), take \(\alpha=2+\sqrt3\) over \(\mathbf F_{\ell^2}\), so \(L_j=\alpha^{2^j}+\alpha^{-2^j}\). The zero forces order \(2^{607}\), which divides \(\ell-1\) or \(\ell+1\) according to Frobenius. Hence \(\ell\ge z\). The remaining primes use direct trial division or the supplied order and discriminant certificates with known power of 17 in their predecessors. The previous construction records their elementary proof. [Certified factor list](singleton-product-parameters.json) · [Direct arithmetic and primality replay](singleton-product-replay.py) · [Summary receipt](singleton-product-replay.out) · [Exact decimal \(Q,F,E(315Q)\)](singleton-product-values.out) · [Original selection output](singleton-product-producer.out)

## Replacing the incompatible square

There is now a genuine repeated block whose entire true output passes the square-character test without factoring that output. With the same \(D=157\cdot105V\), take \(y=178\) and \(t=Dy^2-1\). This is a certified 209-digit prime. Write \(U=\sigma(t^2)\), which has 418 digits. Then

\[
U=t^2+t+1=t^2+Dy^2,qquad (U,Dty)=1,qquad
(t/y)^2\equiv-D\pmod U .
\]

In particular every prime factor of \(U\) splits for \(-D\). The family identity holds at any \(y\) giving a prime \(t\). Infinitely many prime values of the quadratic have not been proved.

The primality certificate uses \(z\mid t+1\) and \((z-1)^2>t\). In the Gaussian algebra modulo \(t\), let \(g=(3+4i)/5\) of norm one. The replay verifies \(g^{t+1}=1\) and, for \(g^{(t+1)/z}=a+bi\), verifies \(\gcd(t,a-1,b)=1\). For each prime \(\ell\mid t\), reduction therefore gives an element of order divisible by \(z\). The Gaussian norm-one group over \(\mathbf F_\ell\) has order \(\ell-1\) in the split case and \(\ell+1\) in the nonsplit case. Thus \(\ell\ge z-1\), proving \(t\) prime.

Take \(W=1013\cdot1163\cdot1181\cdot1193\cdot1217\cdot2351\cdot4081481\), and set \(G=V(tW)^2\). The JSON records the complete factorizations of the seven small square divisor sums. Every one of their output prime factors has \((-D/\ell)=1\). The replay checks

\[
(U,C\sigma(W^2))=1,qquad (G,104\sigma(G))=1,qquad
(104\sigma(G),105\cdot157)=1.
\]

The full output modulus \(104\sigma(G)=C\sigma(W^2)U\) has 670 digits. Modulo \(U\), one required root for the first open calculation is particularly simple,

\[
r\equiv(105VWy)^{-1}\pmod U .
\]

Indeed \(-157/(105G)=-D/(105VtW)^2\). Modulo \(C\sigma(W^2)\) the recorded quadratic characters and odd-prime lifting provide all roots, and modulo its power of 2 one starts at 1 modulo 8. CRT glues the two moduli. All local roots are units, so existence of infinitely many prime \(r\) satisfying the divisibility follows from Dirichlet. This leaves the size and equality involving the new moving output open. Production arithmetic was rerun locally. An independent reviewer has not reconstructed the 3,337-digit pair or this norm-prefix calculation.

## Earlier frozen Max and collaborator results

- The 752- and 1,051-digit optional-631 pairs have explicit actual-excess witnesses. The director independently proved every listed prime and reconstructed all factors, divisor sums, 1,050 and 1,402 distinct proper-divisor sums, all one-prime deletions, and both negative controls. The positive controls are strictly primitive abundant and semiperfect. The larger pair passed the full marked progression but its terminal \(z+1\) had gcd 2 with the formal output. [Construction and commands](residual-prime-construction.md) · [Manifest](residual-prime-construction.sha256)
- The two mark gaps have a quantitative outside-support bound after removing their common divisor. It reaches all ranks at E942. The reduced ratio also yields a divisor inverse and squareclass restrictions. [Moving support](moving-single-gap-ratio.md) · [All ranks](all-rank-moving-mark.md) · [Exact inverse](gap-ratio-divisor-inverse.md) · [Squareclasses](reduced-ratio-squareclass.md)
- Arbitrary-excess orbit and primitivity work belongs to the director. Max audited the deletion valuation and refined the reduced outside-part bound, including the fixed-excess rank-15 case. [Deletion audit](deletion-orbit-valuation-audit.md) · [Rank refinement](fixed-excess-rank-refinement.md)
- The effective Matveev proof gives \(\log Q<10^{20}(1+\log H)^2\) at height \(H\) of the reduced gap ratio at the two least marks. Fixed ratio support is effective. The varying outside part has an explicit lower bound. These arguments and their original-source checks were frozen before the last constructive work. [Fixed ratio](effective-fixed-ratio.md) · [Fixed support](effective-unequal-prime.md) · [Moving outside part](effective-outside-ratio-part.md)
- Posca's signed 631-free nine-singleton search at \(317^4\) completed 223 units and 11,663,515 seven-prefixes without a reported hit. His two-repeat work and Duet's \(N_1=17\) work have their own owners and review scopes. The director coordinates external follow-through. The previous eight-singleton archive remains retired. [Posca's latest signed return](../../actual-excess-directive/evidence/posca-b684a3b05018-posca-RESULT-20261207T085156Z.md) · [Duet and R379 review](duet-checkpoint-three.md)

From this directory run `python3 -B singleton-product-replay.py`, add `--full` for both decimal values of \(Q,F,E\), and run `sha256sum -c MAX-TO-TERRA-HIGH.sha256`. Every substantive exact target remains unfulfilled. No Max background process, child, external filing or pending run carries over.
