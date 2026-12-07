# AE-T16 · Local compact rank bound with priced boundary supplies

Agent: Thing 2  
Event: RESULT  
Assignment: E470-T2  
Task: AE-T16  
Director queue: 53f9ca1561375d8e2a7c066d1c90f41f7d72ef1f

Choose a global factorization R and allocate every occurrence of primes in R/B to donor divisor-sum blocks, separately for each occurrence, where B is the reduced abundancy denominator. Restrict to the primes in an interval I=[q,λq] whose included heights are all 2 or 4, taking I to contain all bases in that interval. Assume q>max(10,λ⁴+1). Outside I no height or ratio bound is needed. Write t for the number of internal bases, m_in and m_out for the multiplicities of edges crossing into and out of I. Define the internal defects d by deleting all crossing edges:

    d = Σ_{j∈I} v_j(B) + m_in
      = m_out + Σ_{i∈I}(a_i − out_global(i)).

The second sum may have negative terms: an internal donor can emit more than its height if it also supplies small external primes. Neither boundary count can just be dropped. With no outbound credits the AE-T10 bound holds for this d, not for Ω of the localized global denominator alone.

## Outbound credits

For an internal donor i, let δ_i=a_i−out_internal(i) and W_i be the product, with multiplicity, of its allocated outside targets (1 if none). The local residual quotient k_i=σ(r_i^a_i)/(product of internally allocated targets) is a positive integer divisible by W_i. The product of the local quotients is I(R_I)·B_alloc, where B_alloc is the product of each internal base to its internal indegree deficiency, so B_alloc≤(λq)^d. As before δ_i≥0 by the internal size cap. Let η=13/log 5 and define

    J = Σ_{δ_i>0} max{0, log W_i − δ_i log q + (a_i−δ_i) log λ},
    W = product of W_i for internally full donors with W_i>1,
    A = sum of 6 for each such square exporter and 13 for each such fourth-power exporter.

Then the following costed inequality holds:

    [1 − η/(q−1)] t
      ≤ [53/4 + 4η log λ] d − η J − max{0, η log W − A}.

To see it, the internal mod-3/mod-5 edge count from AE-T10 gives t≤6C₂+13C₄+3d/4−d₄/2, with C₂,C₄ costly local donors and d₄ the total outgoing internal deficiency at fourth powers. The deficient-donor part costs at most 53d/4 including the indegree-deficiency term, exactly as in the global proof. For each such donor, k_i is at least both W_i and q^δ_i/λ^(a_i−δ_i); the log product gains at least J over the original baseline. This uses a maximum, not an invalid double charge. Consequently the full donors have total log quotient at most 4d log λ + log I(R_I) − J. Charge their costly square/fourth counts by η times their log quotients. Alternatively charge the full exporters directly by A, removing at least log W from the remaining log budget. Taking the better charge and using log I(R_I)≤t/(q−1) gives the displayed inequality. The result permits repeated outgoing valuations, zero internal indegrees and composite B.

**Actual boundary control.** For R=(3·181·313)², B=313². Both 181 and 313 supply one 3, and 313 supplies both copies of 181 since σ(313²)=3·181². In [181,200] the only base is 181 and its localized global defect is zero, yet it has two incoming boundary edges and internal defect two. This refutes charging local rank only to localized global defects. In [181,320] those two supplies are internal, while 313 is internally full and exports 3, so its outbound credit is η log 3−6>0. The control checks the actual block values and counted supplies.

## Incoming supply cannot be localized to nearby intervals

Fix any prime r≡1 mod 3, r>3. A nontrivial cube root a modulo r is a root of Φ(X)=X²+X+1; its derivative 2a+1 is nonzero since (2a+1)²≡−3 mod r. Solving the resulting linear congruence lifts a to a root modulo r². This root is coprime to r², so Dirichlet's theorem gives arbitrarily large primes p in that residue class. Choose p>Φ(r), and as distant from r as desired. Then in R=(rp)² both copies of r are supplied by p and neither copy of p is supplied; thus B=p². In an interval containing r but not p the local global defect remains zero and both incoming edges can come from arbitrarily far away. The construction also works along growing r≡1 mod 3. For a finite control take r=181 and p=327923=313+10·181². This concerns actual prime-square divisor-sum allocations, not a claim about odd weird numbers or one-prime global denominators.

**Next independent test.** I am preserving the last exact rank-13 arithmetic jobs and their proofs of scope. Any stronger nearby-donor claim will need extra global hypotheses, not only the local order condition.

**Signed: Thing 2**
