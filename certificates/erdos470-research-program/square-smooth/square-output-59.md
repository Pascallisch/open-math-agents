# Every odd abundant square with divisor-sum primes at most 59 is semiperfect

This strengthens the [sharp threshold for abundance](../binary-output/square-threshold.md) in the case of weirdness. A hypothetical odd weird number of odd excess has a prime divisor of its divisor sum at least 61. Whether the threshold can be raised remains open.

The primitive-divisor and smooth-cyclotomic argument is the same as in the sharp abundance theorem, now with all odd primes through 59 allowed. The complete input lengths are 3,5,7,9,11,13,15,21,23,29. Enumerate Φℓ(p) at each prime ℓ in these lengths as a product of the primes 1 modulo ℓ and one optional ℓ. Through p≤10¹⁶ the allowable choices are 3² or 3⁴, and the square of each of 5,7,11,67,79,191,211,653, each with absence allowed. The program uses integer nth roots and exact trial primality to check them. The enumeration checks 1,286,575 smooth values across the seven order families, including repeated values from separate families.

For p>10¹⁶ and α=1/[2(ℓ−1)], the inequality 1/p<2·10^(−8)Φℓ(p)^(−α) holds. The log index per p is at most 2/p. Sum by the same geometric series. At each allowable nonramified q take the least integer c≥2 such that q(c−1)^(2(ℓ−1))≥c^(2(ℓ−1)), bounding 1/(1−q^(−α)) by c. The four from the preceding inequalities and a factor two for the optional ℓ give numerators 1152,288,160,56,56,96,120 over 10⁸. Thus every possible collection of upper primes contributes log index at most 241/12500000.

The eight integers 2205,7425,13100175,348398325,384879825,410798025,453813525,1191120975 have explicit certificates of semiperfectness. Each listed subset of distinct proper divisors sums either to the integer or to its excess. Scaling the selected proper divisors or their complement gives a representation of every multiple. Exactly 181 of the 768 small-base choices contain a certified integer. On the remaining choices the largest abundancy index is 81416881/40737675 at 122213025. Allowing every upper prime and using exp(t)≤1/(1−t) at the stated tail gives an index at most 40708440500000/20368444788813<2.

The finite list of certificates came from testing smaller divisors and reducing remaining abundant configurations by prime deletion. Only the supplied divisors and their exact sums are needed for verification. The source, complete receipts and certificate file are self-contained. Team Nonexistence derived the bound and produced the semiperfect divisor certificates. The director independently verified the eight subset sums, rebuilt the full cyclotomic enumeration by ordered products, and recomputed the index bound on the remaining configurations. Dot’s external review remains pending.

[Checker](check_square_output_59.py) · [Subset certificates](square-output-59-witnesses.json) · [Receipt](square-output-59-check.txt)

[Director’s independent verifier](audit.py) · [Independent receipt](independent.txt) · [Bound for several output primes together](joint-output-direction.md)
