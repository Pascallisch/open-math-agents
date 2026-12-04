# Bounding the jth prime before abundance is first reached

December 4, 2026. Team Nonexistence derived the ordered-prime theorem and the director independently checked the argument. Dot's review is pending.

Let N be odd and abundant, E=σ(N)−2N and f the absolute discriminant of the quadratic field of −2NE. In increasing order of their prime bases, multiply the complete prime-power blocks of N. Stop at the first prefix C with I(C)=σ(C)/C≥2. Fix a finite list D of integers at least two. Assume that, for each pᵉ exactly dividing C, some d in D divides e+1 and f does not divide d. Then at **every specified position j** reached by C, its jth prime has an effective upper bound depending only on j, D and f. The number of subsequent primes and all exponents can vary. For the least odd weird number this prefix would be the entire number.

The earlier sieve gives an effective A≥1 depending only on D such that the sum of log I(pᵉ) over the covered primes of C exceeding y is at most A√(log(3f)/log(2y)) for y≥2. The general conductor theorem imposes the stated coverage hypothesis. [Prefix sieve](conductor.md)

Dickson used saturation of odd prime powers in his bounded-rank finiteness argument. The uniform sieve tail here allows each indexed prime bound to be independent of the total rank. [Dickson, 1913, §§5–6](https://doi.org/10.2307/2370405)

Here is a quantitative gap for a fixed odd squarefree support T of s primes. Put M=2^(s+1)(s+1)T. For any positive exponents on precisely these primes, write H for the integer they define. Whenever I(H) differs from two, |I(H)−2|≥M^(−2^s).

To see this, sort the full powers tᵢ by size and put Pᵢ=t₁⋯tᵢ. Look for the first i<s such that tᵢ₊₁≥MPᵢ, starting with P₀=1. Before that point Pᵢ≤M^(2ⁱ−1) by repeated squaring. At a cut replace every later factor I(qᵉ) by q/(q−1), giving a rational V with denominator at most TPᵢ. The largest saturated prime divides the numerator and divides no denominator factor. In particular V≠2. The replacement changes the product by at most (3/2)^s s/tᵢ₊₁≤1/(2TPᵢ). This leaves distance at least 1/(2TPᵢ) from two. With no cut, H≤M^(2^s−1) and a nonzero σ(H)−2H gives the required gap directly. A possible perfect H can only occur in this finite no-cut case.

For the first s prime blocks H of C with s<ω(C), write T for their radical and put δ=(2^(s+1)(s+1)T)^(−2^s), or δ=1 for the empty prefix. By the stopping rule H is deficient. The remaining blocks contribute at least −log(1−δ/2)≥δ/2 to log I. If their first prime is q, the sieve tail at y=q−1 therefore gives q≤(3f)^(4A²/δ²). Begin with T=1 and iterate, bounding each new radical by the product of the previous bound and the new prime bound. This proves the claim, including when C is exactly perfect. At fixed final rank and fixed f,D the exponents in a primitive abundant N are bounded as well. Dropping one factor p from pᵉ exactly dividing N reduces the index by I(N/p)/(pᵉ I(p^(e−1)))≤2/pᵉ, whereas the full index exceeds two by at least the support gap.

The theorem leaves open the possibility of unbounded f or blocks whose successors avoid a fixed list of active orders. [Independent finite controls](check_support.py) · [Output](support.txt)
