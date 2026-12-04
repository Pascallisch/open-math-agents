# The divisor sum of a difference of like powers

Let H=Uᴶ−Vᴶ be odd and squarefree, where U>V≥1 and J≥2. Write D=σ(H). Then U,V are coprime, since a common prime would divide H to at least the Jth power.

* For each odd prime r dividing J put j=J/r^vᵣ(J). The part of D coprime to r satisfies D/r^vᵣ(D)>U^(J−j).
* If h=v₂(J)≥2 put j=J/2^(h−1). The odd part of D satisfies D/2^v₂(D)>U^(3(J−j)/4)/2.

For either choice, B=Uʲ−Vʲ divides H and C=H/B>U^(J−j) by the geometric sum. B and C are coprime by squarefreeness. For every p|H the order of U/V modulo p divides both J and p−1. If r is odd and divides p+1, it cannot divide p−1. The order then divides j and p|B. It follows that r∤σ(C), since σ(C) is a product of prime successors. The part of D coprime to r is at least σ(C)>C.

For the second claim every p≡3 mod 4 dividing H has order dividing j. Every prime p|C is consequently 1 mod 4 and contributes just one factor 2 to σ(C). Here 2^ω(C)≤2C^(1/4). Each prime p≥17 pays for its own factor 2. The corrections 2/5^(1/4), 2/13^(1/4) and their product are each less than 2. Hence the odd part of D is at least σ(C)/2^ω(C)>C^(3/4)/2. This proof applies to any H with the stated factorization.

## Application to the witness equation

Suppose D=2Uᴶ and write M=Uᴶ. The excess of H then equals 2Vᴶ. Since H is abundant it has at least two odd prime factors, forcing 4|D and U even.

For odd r dividing J and U, r^vᵣ(M)<2M^(1/r^vᵣ(J)). For h≥2, 2^v₂(M)<2M^α, where α=1/4+(3/4)·2^(1−h). If all odd prime factors of U divide J, multiply the bounds and use 2^(1+ω(U/2^v₂(U)))≤U=M^(1/J) to obtain

    α + 1/J + ∑_{odd r|U} 1/r^vᵣ(J) > 1.

In particular no such H exists if 4|J and every odd prime r|U satisfies r²|J. If U has an odd prime factor, then J≥36, α≤5/8, and the sum is less than 1/4. Indeed 1/(2k+1)²<1/[4k(k+1)] for k≥1. With no odd prime factor, α+1/J≤7/8 already. Also, when J=12 and 3|U the part of M coprime to 6 exceeds M^(1/24)/4. This follows by multiplying the two individual upper bounds at 2 and 3.

Team Existence identified surviving twelfth-power forms at excess two. Team Nonexistence derived the prime-order allocation inequalities for V=1 and their combined exclusion. The director verified that argument, then established the complementary-divisor inequalities for every positive V, without any assumption of primitive abundance, and checked them on factored controls. [Arithmetic controls](check_allocation.py) · [Output](controls.txt)
