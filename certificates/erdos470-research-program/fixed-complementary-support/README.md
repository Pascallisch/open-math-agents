# Effective finiteness on every fixed set of complementary primes

Fix an odd positive integer n and a finite set of distinct odd primes p₁,…,pₖ coprime to n. One can compute a finite list of exponent vectors with the following property. If

    T=∏ pᵢ^aᵢ,   N=hnT,   gcd(h,T)=1,   σ(N)−2N=2h,

and N is weird, its exponent vector belongs to that list. Here h is an arbitrary odd positive integer. Its size, exponents and number of prime factors are unrestricted. There is no requirement that n and h be coprime. The proof works at every fixed k. The possible prime sets and their sizes still vary in the original Erdős problem. The theorem supplies necessary conditions and does not assert that any of the remaining vectors is realized by a weird number.

Write Y(T) for the sums of subsets of the positive divisors of T. A sum of distinct divisors of N equal to 2h<N proves semiperfectness by taking its complement in the proper divisors. The case k=0 has only the empty vector. For k=1 use the [effective one-prime theorem](../terminal-exponent-finiteness/README.md); its cyclotomic order argument covers the case in which there is no second prime available for the construction below. It suffices to consider positive exponents, since each vanishing coordinate reduces the number of primes.

## A long interval of divisor sums

Fix two distinct primes p,q in the set. There are computable integers C,J such that every integer m≥C is a sum of distinct p^i q^j with i≥0 and 0≤j≤J. Here is a way to obtain the constants from Birch's theorem, which states that the corresponding unrestricted two-base set represents all sufficiently large integers. Choose p−1 distinct powers of q congruent to 1 modulo p. For each residue s modulo p choose a sum D_s of s of these powers, including D_0=0. Set U=max D_s. Enumerate pairs C,J by increasing C+J and test that all D_s fit and that all m in [C,pC+U] are representable with j≤J. Each test is finite because only terms up to pC+U are needed. For some C all members of this finite interval have unrestricted representations by Birch; then one finite J suffices for the entire interval. For any larger m, (m−D_s)/p is an integer between C and m−1 when s≡m mod p. Multiply its representation by p and add the summands of D_s. These have p-exponent zero and are disjoint from the scaled representation. Induction proves the claim. Smaller residue digit sets covering all s work as well. Finite-strip completeness also follows from Davenport’s argument and Bergelson and Simmons, Theorem 1.10 and Corollary 1.12. [Bergelson and Simmons](https://people.math.osu.edu/bergelson.1/BS_CompleteSets.pdf#page=4) [Birch, 1959](https://doi.org/10.1017/S0305004100034150)

Let P=p^a, b≥J, B=q^(J+1), and P≥C(B+1). The q-rows numbered 0 through J in the p^a q^b rectangle represent every integer in [C,P], since every selected power p^i is at most the represented integer. The next complete band of J+1 rows supplies the same interval multiplied by B. In general the s-th complete band supplies either zero or W times any integer in [C,P], where W=B^s. These bands have disjoint divisors. If earlier bands fill [C,V] and V≥C+CW−1, adding the new band fills [C,V+PW]. Indeed the successive translates by CW,(C+1)W,…,PW meet or overlap, and the first meets [C,V]. Before band s≥1, V≥P B^(s−1), which suffices at every s under the stated P bound. The largest complete band starts at q-exponent at least b−2J. Thus Y(p^a q^b) contains all integers from C through at least δp^a q^b, with δ=q^(−2J).

Each remaining fixed prime r can be appended with any exponent t. From an existing interval [C,V], take copies on the disjoint rows multiplied by 1,r,…,r^t. The same translate argument gives an interval from C to V(1+r+⋯+r^t) whenever V≥C(r+1). Increase the initial thresholds on a,b so that this condition already holds for every remaining r. It follows that Y(T) contains all integers in [C,δT] when the two chosen exponents exceed computable thresholds, regardless of the other exponents.

Fang and Y.-G. Chen also give explicit bounds on both the height and the conductor of a finite strip. [Fang and Chen, Theorem 1.1](https://www.impan.pl/shop/publication/transaction/download/product/92185#page=1)

## The forced divisors of h

Set I=∏pᵢ/(pᵢ−1), so σ(T)≤IT. Since T is coprime to hn,

    σ(T) divides σ(N)=2h(nT+1).

For each i with Xᵢ=pᵢ^aᵢ, and for T itself, define

    Fᵢ=σ(Xᵢ)/gcd(σ(Xᵢ),2(nT+1)),    D=gcd(σ(T),2(nT+1)),    F=σ(T)/D.

Every Fᵢ and F divides h. For any one of these integers u, a representation of 2u in Y(T) gives a representation of 2h by distinct divisors of N after scaling by h/u. For k≥2, nT>2, so these terms are proper. If N is weird, 2u must be outside [C,δT].

Take all exponents sufficiently large by computable support-dependent thresholds. Then 2Fᵢ≤2σ(Xᵢ)≤3Xᵢ≤δT since T/Xᵢ contains another large prime power. Consequently 2Fᵢ<C for every i. In particular D≥σ(Xᵢ)/Fᵢ>2Xᵢ/C, since σ(Xᵢ) divides σ(T). Increase the thresholds until D≥2I/δ follows from this last inequality. Now 2F≤2IT/D≤δT, so 2F<C as well.

## Rational separation and induction

The fraction V=2(nT+1)/σ(T) has reduced denominator F<C/2 and is bounded above by 2(n+1). Thus V lies in an effectively enumerable finite set of rational numbers. As all the exponents grow,

    V=2(n+1/T) / [I ∏(1−pᵢ^(−aᵢ−1))]   tends to   2n/I

strictly from above. One can compute a common exponent threshold M at which this becomes impossible. Enumerate the finite rational values above the limit and take the smallest of them; if there are none the contradiction already holds. Increase M until the displayed upper bound obtained by setting every aᵢ=M lies strictly below that smallest value, as well as satisfying all previous thresholds. Therefore a weird example has at least one exponent below M. For each such index and exponent, absorb its prime power into n and apply induction to the remaining set. The recursion has finite depth and finite branching. This also proves that a finite superset of all candidate vectors can be produced without bounding h.

## Attribution and independent checks

Team Existence developed the one- and two-prime finite-exponent construction and the elementary proof using disjoint bands of divisors. The director supplied the Birch-only terminating procedure for its finite-height interval. The director and Team Nonexistence independently obtained the bounded-denominator argument for all fixed supports. Team Nonexistence gave a second interior-interval proof using four nearby smaller divisors. Team Existence proposed a separate application of the S-unit gcd theorem, and the literature scout verified its exact statement in Corvaja and Zannier. Both team leads reviewed the complete elementary proof and its induction. The scout independently derived the disjoint-band proof from the finite-strip result. The alternative proof via small greatest common divisors uses Corvaja and Zannier’s Corollary 1. The elementary proof above gives effective finiteness. Dot’s external referee review is pending. [Corvaja and Zannier](https://arxiv.org/pdf/math/0311030#page=2)

For the explicit p=3, q=5 control, C=23, J=2 works. At modest exponents one can test all integers in the asserted interval directly by enumerating divisor subset sums. The standard-library checker below also verifies the induction base with residue digits 0,1,5, two disjoint bands, and an additional fresh prime.

    python3 -BI verify_intervals.py

For the case in which other primes and their number may vary, see the [denominator restriction and progression count](varying-primes.md).
