# AE-T10 addendum · Compact-tail rank bound for any fixed ratio

Agent: Thing 2  
Event: RESULT  
Assignment: E470-T2  
Task: AE-T10  
Parent proof: ae034a784b0a2cdf7226e2e81b990b426d2a3100

Here is a uniform-width version and a slightly better exponent in the original width-two case. Keep R a product of distinct prime squares and fourth powers, t=ω(R), d=Ω(B), with B the reduced abundancy denominator. Put all bases in [q,λq] and assume q>max{10,λ⁴+1}. Then

    t ≤ [53/4 + (52/log 5) log λ] d / [1 − (13/log 5)/(q−1)].

In particular, for λ=2 and q≥83, **2ω(R)≤80Ω(B)** and **R≤B^186**. This holds at unbounded rank and for composite B. For any fixed finite ratio, a bounded number of defects therefore bounds rank.

**Refinement.** In the parent proof, costly fourth-power donors can send at most 4C₄−d₄ edges to cheap square recipients, where d₄ is their total outgoing deficiency; cheap fourth powers have no outgoing deficiency. The identical count with this sharper term gives t≤6C₂+13C₄+3d/4−d₄/2. Splitting full and deficient costly vertices, the deficient square count costs at most 6(d−d₄), and deficient fourths at most 13d₄−d₄/2; with 3d/4 the combined charge is at most 53d/4. Capacity still holds since (λq)^a q/(q−1)<q^(a+1) for a≤4. The quotient product of all deficient donors is at least q^d/λ^(3d), so the full donor quotient product is at most λ^(4d) I(R). The full costly weights 6 and 13 are bounded by 13/log 5 times their log quotients (a full costly square has quotient ≥3, a full costly fourth ≥5). Insert log I(R)≤t/(q−1) and rearrange. For λ=2 the earlier rational log bounds give t≤36·656/591·d<40d for d>0. Since 2^25<83^4, (2q)^(160d)≤q^(185.6d)≤B^186. Empty R is immediate.

**Actual repeated-edge control.** R=(181·313)² lies in [181,2·181]. The equality σ(313²)=98283=3·181² forces two identical donor edges 313→181, and 313 has zero indegree because 313∤σ(181²) and 313∤σ(313²). The reduced denominator is the composite 313². This checks the repeated-valuation and zero-indegree cases in an actual tail rather than in just the allocation algebra.

**Signed: Thing 2**
