# Three divisor families and a complementary search for a witness

An odd number N with positive excess E=σ(N)−2N is semiperfect as soon as E can be expressed as a sum of distinct proper divisors. The complementary proper divisors sum to N. Put v=v₃(N). At E≤3^(v+1), three families 3^i, a·3^i, b·3^i are available whenever their distinct 3-free coefficients divide the cofactor.

* With a=5, every E>(5b−11)/2 is represented. With a=7, every E≥3b is represented. Explicit missing targets show the leading constants are sharp, even if all the permitted powers of 3 on b are used. [Sharp linear bounds](linear-families.md)
* The first coefficient can also grow without bound. At a=3^k±2, a short ternary induction and a correction using just 2k low columns give an explicit polynomial threshold. When b is coprime to 3^k±1, every target beyond it is covered. A residue criterion handles further b. A script produces the actual summands. [Infinite families and constructor](infinite-first.md)
* For every odd 3-free 5≤a≤97, every odd 3-free b distinct from 1,a works after a threshold polynomial in b at fixed a. Separate finite carry-graph computations use variance and conditional means. [Proof, precise cutoff algorithm and audit](graph-audit.md)
* On the constructive side, two independent Pell enumerations found no 3-free square companion through a root of 10^350 when the squarefree part of the divisor sum is at most 10000. Of the 423 possible squarefree parts in this range, 233 were excluded for every root size. [Proof, computational evidence and unrestricted exclusions](pell-audit.md)

All results concern the stated arithmetic families. The existence of an odd weird number remains open in this investigation. Team Existence, Team Nonexistence, the literature scout and the director contributed as attributed in each proof.
