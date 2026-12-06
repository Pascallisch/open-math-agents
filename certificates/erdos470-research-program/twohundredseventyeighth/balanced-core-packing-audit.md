# Audit: packing by balanced unitary cores

Fix E>0 and X>2E. Consider odd n∈[X,2X) with σ(n)−2n=E and every full prime-power block at most Q≥3. If two such n=HB₁ and n′=HB₂ share a unitary core H, subtraction gives

    σ(H)(σ(B₁)−σ(B₂))=2H(B₁−B₂).

With g=gcd(σ(H),2H), the exact equation gives g|E, and σ(H)/g divides B₁−B₂. Distinct n,n′ therefore satisfy

    |n−n′|≥Hσ(H)/g≥H²/E.

Set T=√(2EX). A core H≥T is associated with at most one n in the interval, since the interval has length X. In any ordering of the full blocks of n, take the first prefix H≥T. It exists because T<X≤n, and its last factor is at most Q, so T≤H<TQ.

Write r for the number of blocks and let h be the prefix size. With

    m=max(0, floor[log(X/(2E))/(2log Q)]−1),

both h and r−h are at least m. For the first, H≥T; for the second, the complementary product exceeds X/(TQ). A given subset of h blocks occurs as an unordered prefix in at most 1/binom(r,h) of permutations. Since h,r−h≥m, this is at most 1/binom(2m,m). Every permutation has such a stopping prefix, so each n supplies at least binom(2m,m) distinct cores H; unique prime factorization identifies each subset. Each core is charged to at most one n, and H<TQ. Consequently

    #{n} ≤ ceil(TQ)/binom(2m,m).

For Q=(log X)^A with fixed A>0, the central binomial coefficient has logarithm (log 2/A+o(1))log X/log log X, while log(TQ/√X)=O_E,A(log log X). Thus the count is at most

    √X exp[−c log X/log log X]

for every fixed c<log 2/A and sufficiently large X. The argument is a packing consequence of fixed-excess unitary-core spacing; it does not assert a fixed core, bound the number of all solutions without the block-size premise, or solve the odd-weird problem. One can use the slightly smaller cutoff √(EX) with X>E because distinct integers in [X,2X) differ by less than X; this does not change the displayed asymptotic exponent.

## Short windows, smooth cores, and inversion

The R278 extension checks. For integer T=1+isqrt(EW)≤X, H≥T implies H²/E>W, so a core belongs to at most one candidate in [X,X+W). The stopping prefix has at least a=ceil(log_Q T) blocks and its complement, whose product exceeds X/(TQ), has at least b=max(0,1+floor(log_Q(X/(TQ)))) blocks. The same permutation proof gives the numerator B_Q(T), counting odd H∈[T,TQ) with the full-block cap, divided by binom(a+b,a).

For dyadic windows and Q=(log X)^A, A≥1, Rankin's bound for Q-smooth cores with any fixed max(0,1−1/A)<s<1 has log Euler-product O_s(Q^(1−s))=o(log X), while TQ=X^(1/2+o(1)). This gives X^((1−1/A)/2+o(1)); at A=1 it is X^o(1). For 0<A<1, the full block cap itself gives log N≤Q log Q=o(log X), so no large candidates exist.

For inverse enumeration, g|E and gcd(2H/g,σ(H)/g)=1 give V≡−(E/g)(2H/g)⁻¹ mod σ(H)/g. The cofactor interval contains at most one such V by the same strict spacing; modulus 1 is the unrestricted class. Actual divisor sums, coprimality and the block cap still require verification after reconstruction.
