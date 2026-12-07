# Exact two-singleton decision for one E942 prefix

Internal existence-lead computation, 7 December 2026. Independent review and Dot approval remain outstanding. This closes exactly two fresh singleton terminals after the x=1319 prefix below, not other prefixes, exponents or support shapes. It includes and supersedes the selected common-71 subcase in `terra-e942-shared-output.md`.

Let

    V=317^4·631·1423·1447·1453·1471·1531·1543·1319²,
    A=104 sigma(V), C=105V, d=C-A>0.

Suppose Q=V r s with distinct fresh primes 942<r<s. Exact equality requires

    A(r+1)(s+1)=C r s+157,
    (d r-A)s=A(r+1)-157.

The numerator is positive, so dr>A and r>=floor(A/d)+1=161927. Since s>r, the left side's index cannot exceed A(1+1/r)^2, while the target index is strictly above C; hence dr²<2Ar+A. The exact positive quadratic root gives r<=323853. The true divisor-sum equation modulo 3 forces r=1 mod3. For each such prime in this complete interval, the second equation forces one rational value of s; no upper limit on s is imposed.

The independent stdlib sieve reaches 53,975 integers in the residue class and 6,531 primes. For none is the forced s integral, so no pair exists. A planted equality with altered coefficients, 84 sigma(11)sigma(23)=95·11·23+157, checks the quotient orientation. `terra-e942-prefix-two-terminal.py` prints the counts and halts if an integral terminal appears.

The earlier certified formal-residue family after this prefix remains a useful countercontrol, but it is deficient and does not change this exact decision. This finite search is a directed completion of a concrete prefix, not a scan of unknown E942 candidates.
