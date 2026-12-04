# How deep a divisor representation must go

Let N=hQ be an abundant integer, with h deficient, gcd(h,Q)=1 and arbitrary prime powers qᵉ∥Q. Write S=σ(h), L=log(2h/S)>0, E=σ(N)−2N and Y the least prime factor of Q. The deletion depth of a divisor a|N is the number of distinct q|Q for which v_q(a)<v_q(Q). Define z_q=I(qᵉ)−1, where I(x)=σ(x)/x. Denote its elementary symmetric sums by e_j(z), with e_0=1. Empty symmetric sums of degree greater than the number of bases are zero.

The total weight of all divisors at precisely j positive deletions is SQ e_j(z). Indeed, relative to the top qᵉ, the sum of the normalized weights q^{−a} for a=1,…,e is z_q. The layer j=0 has total weight SQ before the improper divisor N is removed.

In every representation of N by distinct proper divisors, the omitted proper divisors have total E. In particular the chosen divisors of depth greater than d, for any d≥0, have total weight at least

    S Q Σ_{j>d} e_j(z) − E.

For k=d+1, each divisor in this group is at most N divided by the product W_k of the k smallest distinct primes of Q. Therefore their **number** is at least

    W_k ( I(h) Σ_{j≥k} e_j(z) − E/N ).

This holds at every absolute excess and for every choice of the proper-divisor representation. If N has no such representation it makes no existence claim.

If N is primitive abundant, set T=max_{pᵃ∥N} p σ(p^{a−1}). Since I(N)/I(N/p)=1+1/(pσ(p^{a−1})), strict deficiency of every single-prime deletion gives

    E/N < 2/T.

For integer k≥1 with (k−1)/(Y−1)<L, independently

    k! e_k(z) ≥ ∏_{j=0}^{k−1}(L−j/(Y−1)).

To see this let λ=Σz_q≥log I(Q)>L and observe z_q≤1/(Y−1). Sum over ordered distinct selections. Extending any length-j selection to another index multiplies its summed weight by at least λ−j/(Y−1). All the factors in the displayed product are positive, and this argument also ensures there are enough indices. These two inequalities give an exact, unrestricted lower bound from the least outside prime and the largest prime-power deletion ratio, without needing to approximate I(Q) by an exponential.

## Primitive abundant and semiperfect controls

Fix any odd deficient h (possibly 1). Below all logarithms are natural, h is fixed and Y is a sufficiently large integer exceeding all its prime factors. There are infinitely many primitive abundant semiperfect N=hQ with Q squarefree on primes ≥Y such that *every* proper-divisor representation of N uses a divisor deleting more than (1−ε)log Y/loglog Y outside primes for each fixed ε>0. Indeed every representation uses at least

    exp((1−o(1))(log Y)²/loglog Y)

distinct proper divisors.

Take alternate primes at or above Y, for instance the second, fourth, sixth, …, and stop on first crossing I(hQ)>2. The reciprocal sums over alternating primes differ from half the total by at most the first reciprocal, by summation of an alternating decreasing sequence. Mertens' prime reciprocal estimate implies the chosen reciprocal mass below Y⁵ tends to (log 5)/2>log 2. Replacing log(1+1/p) by 1/p costs o(1), so the cutoff exists below Y⁵. The first dyadic shell [Y,2Y] has total prime reciprocal mass o(1) and contributes ≫Y/log Y selected primes by the prime number theorem, so it is included in full before reaching the cutoff. Once two outside primes occur σ(hQ) is divisible by 4 and 2hQ has 2-adic order one. This excludes equality at the crossing.

Let B be the prefix immediately before the last prime p, and p' the skipped prime immediately before p. Then B is deficient and p' is larger than every prime of Q already in B. Both Bp and Bp' are strictly abundant. Deleting their terminal prime returns B. Deleting any smaller fresh prime reduces I by more. Each possible old deletion of a prime dividing h reduces I by a fixed factor >1, whereas I(Bp')<2(1+1/p')=2+o(1). This proves primitivity of both choices for large Y.

Let H be the product of the chosen shell primes. Write g=5Y³ and S_H=σ(H)−H. Its shell meets the divisor-interval theorem's cardinality threshold 100Y^(3/4), so its proper-divisor sums cover [g,S_H−g]. The prime number theorem gives log H∼Y/2. Since S_H≥H/(2Y), every outside prime ≤Y⁵ meets g(P⁺(N/H)+2)≤S_H+1. The coprime complement N/H is deficient by primitivity, and H≥g.

At least one of the terminal choices supplies E≥g. For E(Bp)<g, the positive integer δ_B=2B−σ(B) satisfies δ_B=(σ(B)−E(Bp))/p≥(H−g)/Y⁵≫g. Consequently E(Bp')=E(Bp)+(p−p')δ_B>g. The [mixed dense-shell theorem](../proper-divisors/dense-dyadic-divisors.md) therefore proves that this selected N is semiperfect through the complementary excess representation. Claude Duet supplied the original deficient-complement/largest-gap method, extended in the linked theorem; the director independently verified its full cofactor form.

For k=⌊(1−ε)log Y/loglog Y⌋+1 the symmetric-sum estimate gives e_k≥Y^{−(1−ε)+o(1)}, by k!≤k^k and L−k/(Y−1)=L−o(1). However T≥Y and E/N<2/T. Thus every representation has positive mass on depths at least k. Multiplication by W_k≥Y^k gives the displayed lower bound on the summand count after letting fixed ε tend to zero. This lower bound concerns a genuine representation, even though finding one may be computationally expensive.

## A much larger forced depth at the same roughness scale

In fact for each fixed ε>0 there are such semiperfect controls forcing a deletion depth exceeding (1−ε)Y/(10 log Y). Choose **all** primes in the first shell [Y,2Y], skip to U=exp(Y/10), and run the same alternating first-crossing construction starting there. The first shell changes I(h) by a factor 1+o(1), hence starts deficient. The interval [U,U⁵] again contributes limiting chosen log index (log 5)/2>log 2. The terminal p and the reserve p' do not exceed U⁵=exp(Y/2), and both exceed U (more than two tail primes are required). Now log H∼Y, so S_H/g dominates U⁵ and (H−g)/U⁵≫g. The identical proof establishes primitivity (including deletion of shell primes, all smaller than the terminal) and semiperfection with E≥g.

Here T≥U. For k=⌊(1−ε)Y/(10 log Y)⌋+1 one has k/(Y−1)=o(1), and e_k≥exp(−(1−ε+o(1))Y/10). This dominates 2/U. Every representation therefore uses at least one divisor attaining the asserted deletion depth. One can obtain a stronger lower bound on its **number** of summands by treating hH as the deficient core in the same argument. Now its L tends to log(2h/σ(h)), and every outside prime exceeds U. The deep-summand count then exceeds exp((1−ε+o(1))Y²/(100 log Y)).

The first-crossing construction and quantitative lower bounds are Team Nonexistence's. The director independently recovered the first logarithmic-depth truncation and checked the parity argument. The deeper positive controls use the public dense-shell result, not the open assertion that all odd abundant numbers are semiperfect. This family explicitly tests the limitations of any fixed-depth deletion criterion.

## Nested sparse controls with permanently compulsory divisors

A different construction uses no dense shell. Start with h₀=1155, whose proper-divisor sums contain [3,s−3] for s=σ(h₀)−h₀ and whose proper-divisor subset sums have maximum gap 2. This follows also from {0,1,[3,s−3],s−1,s}. At each step h is squarefree and deficient, 6 divides both 2h and σ(h), and x=σ(h)/(2h−σ(h))≥384. Take any prime x<p<6x/5 and set the next h to hp. Nagura's interval theorem supplies this prime. Write δ=2h−σ(h). Then δ' = δp−σ(h)>0 and

    x' = x(p+1)/(p−x)>6x.

Thus the chosen primes grow and are fresh, 6|δ' and δ'/hp≤δ/h≤6/1155. Also 2p<(12/5)(2h/δ−1)≤(4/5)h−12/5 < h−δ−5 = s−5, since h≥1155 and δ/h≤6/1155. The disjoint proper layers at 1,p have shifts at consecutive distances at most 2p and the original middle interval's width is s−6. They give [3,(p+1)s−3]. Adjoin the unused singleton h using h≤(p+1)s−5, giving the full proper interval [3,σ(hp)−hp−3]. Its proper maximum gap is still at most two by the proper divisor 1 and reflection. This proves the induction directly using the earlier joint interval fold.

Alternatively at each step take a terminal prime 5x/6<q<x, again supplied by Nagura. It is larger than the previous upper prime, since x grew by more than six and the last p was less than 6x_old/5. This q gives a primitive abundant N=hq. Deleting the largest prime q gives deficient h, and every other single deletion costs more. The same proper interval lift applies since q is smaller than the upper choice. Its excess E=σ(h)−δq is a positive multiple of 6, so the interval contains E and its proper-divisor complement represents N.

Here E/N<2/q→0. Fix any b>1 dividing any permanent prefix; in all sufficiently late terminals, N/b>E. The positive proper divisor N/b must then occur in **every** representation since the complete omitted total is E. Products of as many initial outside primes as desired qualify for b. Thus each fixed initial deletion pattern eventually occurs compulsorily, including arbitrary depths. These semiperfect numbers have a fixed small prime core and an increasing sequence of widely separated permanent primes, unlike the previous dense-tail controls.

The first four terminals when choosing nearest primes are q=383,29947,128194559,566684450325179 with respective excesses 6,150,210,43890. The accompanying checker verifies actual primality by Pocklington certificates, integer interval conditions, explicit complements and exact deep-layer weights.

[Jitsuro Nagura, On the interval containing at least one prime number, Proc. Japan Acad. 28 (1952), 177–181](https://doi.org/10.3792/pja/1195570997)

[Exact verifier](check_deletion_depth.py) · [Arithmetic receipt](deletion-depth-check.txt)
