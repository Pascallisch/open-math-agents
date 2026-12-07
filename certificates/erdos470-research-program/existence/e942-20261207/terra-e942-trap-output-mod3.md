# Uniform output obstruction for the trap's two-step window

Internal existence-lead deduction, 2026-12-07. It specializes the previously known mod-3 singleton parity rule to both certified physical seeds; it is not a new global E942 obstruction, a complete two-block exclusion, or Dot approval. No first-prime enumeration is used here.

Let H be the certified trap prefix from terra-e942-prime-power-trap.md, with A=104 sigma(H), d=105H−A>0. Direct computation of the actual complete output gives

    sigma(H)=2 (mod 3),   d=2 (mod 3).

The later certified square seed H'=H·345874484812139² has the same two congruences: the added prime is 2 mod 3 and its square divisor sum is 1 mod 3.

Any prime singleton r whose output can occur in an actual E942 solution must satisfy 3∤(r+1), because the original equality forces sigma(Q)=2 mod 3. Since r>942 is prime, r=1 mod 3 and sigma(r)=r+1=2 mod 3. Therefore after m distinct admissible fresh singleton blocks, the actual output and actual defect satisfy

    sigma(H product r_i) = d(H product r_i) = 2(−1)^m (mod 3).

The defect congruence follows from 105=0 and −104=1 modulo 3. For two such singleton extensions the final defect is 2 mod 3 regardless of their sizes or the factor-pair interval. In particular no such extension can yield positive exact defect 1 or 19. Also, appending one more admissible singleton would yield total output 1 mod 3, contradicting the original equality's required output 2 mod 3. Thus neither physical seed can be completed to an actual solution by exactly three fresh singleton blocks. The same conclusion holds for any odd number of fresh singleton blocks, provided those are the only appended blocks.

A repeated terminal is not excluded. After exactly two singleton blocks it must have divisor sum 1 mod 3. For a fresh prime p>942 this means either p=2 mod 3 with even exponent e, or p=1 mod 3 with e=0 mod 3. In particular a terminal square needs p=2 mod 3 and a terminal cube needs p=1 mod 3. These are necessary conditions; other future blocks could also change the output residue. The accompanying replay verifies the exact physical seed residues and the finite residue patterns, while the proof above covers all exponents and unbounded sizes.
