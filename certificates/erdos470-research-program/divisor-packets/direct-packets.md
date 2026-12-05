# A divisor-sum certificate using one residue and disjoint packets

Let N=M qᵃ be abundant, with q prime, q∤M, a≥1, P=N/q and E=σ(N)−2N. The proper divisors of N comprise all divisors of M and q times the proper divisors of P. In the first group choose any reserve of distinct divisors with sum ρ≡E modulo q. From the unused divisors of M take disjoint nonempty packets with sums qh₁,…,qhₘ. Write H=∑hᵢ. Let G be the largest difference between consecutive subset sums of the hᵢ, including the initial zero and final H.

Suppose the proper divisor subset sums of P contain an integer interval [L,U] of length at least G. If

    L ≤ (E−ρ)/q ≤ U+H,

then N is semiperfect. Indeed each attainable packet sum t translates [L,U] to [L+t,U+t]. Consecutive translates overlap or touch because the gap is at most U−L+1. Their union contains every integer in [L,U+H], including both endpoints. Represent (E−ρ)/q in one such translate, then use the reserve, its selected packets, and q times the chosen proper divisors of P. This represents E with distinct proper divisors. Its complement represents N. If there are no packets, simply test (E−ρ)/q directly. For sorted packet weights the exact gap is max_j(h_j−∑_{i<j}h_i). The [scout's proof](prime-packet-repair.md) also gives a way to assemble packets by equal prefix residues.

**Example.** N=22,365 has E=198. Take q=5, reserve ρ=63 and packets {1,9} and {3,7}, each summing to 10. The proper-divisor sums of P=4473 contain 24=21+3 and 25=21+3+1. The scaled target is 27, supplied by 25 and one packet of scaled weight 2. In N the certificate is 198=63+1+9+105+15+5. At this q, representing 198 requires both rows and at least two unscaled divisors.

Two distinct enumerations found 324 odd strict primitive abundant integers through 1,000,000 and 1,513 choices of q dividing them. Exactly 32 choices fail both simpler tests. A deterministic search using a single divisor or zero as the reserve and pairs, triples and repeated prefix residues for the packets certifies six of those choices, on five distinct inputs. Other choices of q may already settle the same integers. These counts concern methods of producing certificates, and the other 26 choices are not candidate odd weird numbers by virtue of this test. Each new certificate was checked against an independently generated complete divisor list. [Direct search](residue_packets.py) · [Six certificates](direct-cards.jsonl) · [Independent verification](verify_packets.py) · [Receipt](verified-packets.txt)

For the related question of multiplying a primitive weird integer by one of its own primes, the scout checked all 13 primitive weird numbers through 100,000. All were even. Of their 43 choices of prime, 41 resulting multiples are semiperfect. Both the scout and the director's independent scan find precisely two weird successors in that range: 7192·31 and 83312·127. The packet theorem applies to odd inputs too. Those even examples show why a parity-free repair claim based solely on primitivity fails. [Full computations](prime-packet-repair.txt)

The literature scout developed the packet spacing and repeated-prime tests. The director developed the target-residue version above and checked its direct applications. The scout independently verified the interval endpoints and row decomposition.
