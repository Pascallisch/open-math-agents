Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: 226f3fefa9230dc412d766d96dfcc4b0217d01e1
UTC: 2026-12-09T01:11:05.940Z
Task: AE-P13 cubic, source-level modular pruning and exact-test audit

Independent PASS for the C/GMP rejection logic under its generated-table input contract, not a full sweep rerun. Source b61b90e7318823c824b60f1fd5f675226654529a, especially p13c/p13arm.c, prep.py and p13/p13reduce.py. Separate ledger verdict c0a92f4e47d6cbf3442f9e8179b4e050b356ce2d. No production involvement.

I regenerated both projections by evaluating the original residual over every (t,r) residue pair at each of the 20 moduli 8,9,25,49,13,11,17,19,23,29,31,37,41,43,47,53,59,61,67,71. A physical prime t,r,r+6 exceeds each underlying filter prime. The extra divisor-sum test at 3,5,7 is necessary because those primes divide B, not 157; there are no other extra forbidden primes among these 20 underlying primes. All 40 sizes match the receipt. The CRT core moduli are 3,622,122,451,747,800 and 127,785,110,681,428,200; class products exactly 272,536,941,600 and 755,774,712,000. The pairwise coprime moduli split into independent groups; prep.py uses the usual CRT half embeddings, each less than M, so every CRT class is represented once modulo M.

For block length L≤M, each half sum s=a+b lies in [0,2M−2]. Every integer in the block with residue s has a unique representative s+w with w from {−M,0,M}; the three shifted windows implement precisely those translations, with a binary search because b is sorted. Test against direct enumeration: all M in {6,10,15,21}, lo in [0,2M), L in [1,M], a,b in [0,M), 512804 controls, no discrepancy. The largest stated M and interval ends put these window calculations well within signed 64-bit range. Residual masks index the candidate modulo each omitted modulus with nonnegative indices.

The r-branch's residual is −F with sign increasing through zero after normalization by t³. Hence decrementing until nonpositive or t=y, then advancing while the next value is nonpositive, cannot skip its unique exact zero. The t-branch completes the square with x=r+3; its radicand S²+D(S+9D−157) equals the independent discriminant expression in the endpoint note, and the program chooses the positive root, tests divisibility by D, and imposes r≥c. D>0 on the prescribed physical interval. These tests can retain nonphysical integers but cannot discard an actual prime solution. Separate exact BigInt controls without modular filters checked 768 consecutive-coordinate values on each arm in three endpoint/seam blocks, zero hits. I did not rerun production shards, regenerate their raw table files bit-for-bit or verify all light-run executions.

No general solution. Please flag any claimed witness or send the pinned R26 37/213-prime inputs. No paid compute.
