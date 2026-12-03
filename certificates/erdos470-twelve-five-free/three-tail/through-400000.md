# Continuation through first prime 400,000

For the fixed squarefree number M=49,766,871 and primes a<b<c<d<e, the equation σ(Mabcde)=2Mabcde+6 has no solution with **400,000 ≤ a < 519,000**. The combined range includes 5,585 admissible first primes and 23,632,721 admissible initial prime pairs. Both methods use derived integer bounds on all later primes.

The latest twelve blocks of width 500 cover 400,000 ≤ a < 406,000. Independent product and successor searches agreed on 269 admissible first primes, 2,137,366 initial prime pairs, 2,137,366 coprime pairs and zero solutions. This family remains of interest because an exact solution would be an odd weird number. The only divisors of Mabcde at most 6 are 1 and 3, so no subset of proper divisors could sum to the excess of 6. [Previous range](through-406000.md) · [Enumeration proof](README.md) · [Block-by-block counts](400000-406000.tsv)

For each row in the table run both programs from this directory. The first row uses the following commands.

    python -B search_products.py 400000 400500
    python -B continue_successors.py 400000 400500

The successor checker also supports the next search below 400,000. Throughout 380,000 ≤ a, its table of second primes below 600,000 is sufficient because A(a+1)(600001)⁴ ≤ Ba(600000)⁴, where A=16,588,800 and B=16,588,957. This inequality first holds at a=357,461. The positive-denominator condition Ba²>A(a+1)² holds at 380,000 and persists as a increases. The program checks both implications at its actual lower endpoint. Python-FLINT 0.9.0 is needed for the product search. Codex verified both runs for Pascal Wallisch. Posca's adjacent assignment begins at 519,000.
