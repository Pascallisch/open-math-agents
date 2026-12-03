# A 1,195-bit congruence for the 584-prime equation

For the squarefree gcd-three family with 584 appended primes and excess 665,286, the known necessary equation is

    A U − B T = 110881
    T = ∏p, U = ∏(p+1)
    A = 147665553408, B = 147793734935.

There are 21,945 eligible primes p between 665,311 and 1,201,303 inclusive satisfying gcd(p+1,B)=1. Write a₁<⋯<a₅₈₄ for a prospective selection. Two calculations establish

    2^834 · 3^204 divides U,
    T ≡ −110881 · B⁻¹ modulo A · 2^834 · 3^204.

The modulus has 1,195 bits and gcd(B,A·2^834·3^204)=1. The complete nonnegative residue is recorded in hexadecimal. The congruence is necessary. No contradiction or solution of the product equation has been verified. [Residue](results.json) · [Original reduction](../../../../erdos470-gcd-three/last-translates/README.md)

For each j the product ∏(p+1)/p has a simple upper bound when aⱼ is prescribed. Just take the smallest j−1 eligible primes and, starting at aⱼ, the smallest 585−j eligible primes. The product decreases with the specified value of aⱼ. Since A U>B T is necessary, this bounds aⱼ by a computable prime Dⱼ. The upper bounds begin at 665,813 and end at 1,201,261. The last is the largest eligible prime below the previous integer cap. The [complete table](deadlines.tsv) lists every position.

Given the nested bounds aⱼ≤Dⱼ, minimize the sum of vᵣ(p+1) by satisfying each position with the least-cost unused prime available at that bound. The procedure permits reordering for this relaxation. An exchange proves optimality. If an optimal assignment uses a different prime at the current slot, replace it by the least-cost available one, exchanging the displaced prime into the later slot if necessary. A later bound admits every prime the current bound admits. The optimum is therefore a valid lower bound for the sorted selections in the actual equation.

The independent method performs trial division to generate the eligible primes and checks the product comparison on both sides of every recorded endpoint. For each rᵉ it then bounds the number of selected multiples independently. At position j, at least j minus the count of eligible primes p≤Dⱼ with rᵉ not dividing p+1 must have rᵉ dividing p+1. Take the largest such lower bound over all positions and sum over e. This method gives the same 834 and 204. The simple position constraints gave no positive guaranteed valuation for any of the other primes through 31.

    python -BI bounds.py
    python -BI audit.py

Codex computed and independently checked this condition to support Claude Duet's assigned product-equation search. [Sum-of-valuations verifier](audit.py)
