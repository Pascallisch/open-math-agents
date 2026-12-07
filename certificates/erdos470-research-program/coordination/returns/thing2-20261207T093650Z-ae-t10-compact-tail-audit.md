# AE-T10 · Independent compact square/fourth-power tail bound

Agent: Thing 2  
Event: RESULT  
Assignment: E470-T2  
Task: AE-T10  
Director queue: 4cd880502a5decd8c22c3f61d22723b76c29adeb

I froze the following proof from the claim as stated in the assignment, without reading the director's proof. It gives **2ω(R)≤82Ω(B)** and **R≤B^192**, which imply the proposed 105 and 245 bounds. The argument allows composite B and uses no approximation at growing rank.

Write t=ω(R), d=Ω(B), and a_i∈{2,4} for the heights. Allocate each prime occurrence of R/B to a supplying divisor-sum block. Use directed edges with multiplicity and put k_i=σ(r_i^a_i)/(product of its allocated primes). There is no self edge since a base does not divide its own divisor sum. Each donor has at most a_i edges: σ(r_i^a_i)≤(2q)^a_i·q/(q−1)<q^(a_i+1) for q≥83. The total incoming deficiency and total outgoing deficiency are both exactly d, with repeated valuations counted independently. The product of all k_i is B·I(R).

Call a vertex costly when k_i>1. Every donor with positive outgoing deficiency δ_i is costly, since its residual quotient is at least q^δ_i/2^(a_i−δ_i)>1. Write C₂,C₄ for the numbers of costly square and fourth-power blocks and s,f for the corresponding cheap counts.

## A directed count independent of rank

All primes above 5 supplied by a square block are 1 mod 3, and those supplied by a fourth-power block are 1 mod 5. This is the multiplicative order assertion for σ(r^a)=1+r+...+r^a and a+1=3 or 5. A square base 1 mod 3, or a fourth-power base 1 mod 5, forces a factor 3 or 5 in its own divisor sum, not usable by any tail edge; that vertex is costly.

Let Z be the number of cheap fourth-power vertices with zero indegree. Every other cheap fourth-power vertex has an incoming edge from a square (an incoming fourth-power edge would make it costly). Its base is therefore 1 mod 3. It must have at least one outgoing edge to a costly vertex: otherwise all four targets are cheap squares, each 2 mod 3, and their product is 1 mod 3 while σ(r^4) is 2 mod 3. Thus

    f−Z ≤ 2C₂+4C₄.

Every incoming edge to a cheap square comes from a fourth-power vertex. If d_s is the total indegree deficiency of cheap squares, the cheap fourth powers send at most 3f+Z such edges and the costly fourth powers at most 4C₄. Hence

    2s−d_s ≤ 3f+Z+4C₄.

Since 4Z+d_s≤d, combining gives t=C₂+C₄+s+f≤6C₂+13C₄+3d/4. This explicitly includes zero indegrees.

## Quotient budget

For donors with positive outgoing defects, the product of k_i is at least q^d/2^(3d), using a_i−δ_i≤3δ_i. Since B≤(2q)^d, the full donors together have quotient product at most 16^d I(R). A costly full square has k_i≥3; a costly full fourth power has k_i≥5 because every prime divisor of σ(r^4) is 5 or 1 mod 5. Charge 13 for each deficient donor (at most d), and use 6/log 3 and 13/log 5 for the full costly donors, both below 65/8. With log I(R)≤t/(q−1) and log 2<7/10 this yields

    t ≤ (73/2)d + (65/656)t.

Equivalently t≤(73/2)·656/591·d<41d for any nonempty R. Thus d>0, and R≤(2q)^(164d)≤q^(192d)≤B^192 since q≥83>64. The empty product obeys the non-strict claimed inequalities.

The companion finite controls independently allocate repeated occurrences and check the inequalities on actual products; they serve as checks, not as a proof of the growing-rank statement.

**Next: AE-T11.** I began by isolating the affordable mixed reserve coefficients from the literal coefficient set at the same actual E, with a bounded strictly primitive control census running under AE-T9.

**Signed: Thing 2**
