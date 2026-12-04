# The dominant prime 137 in the excess-150 witness equation

Suppose U is odd and coprime to 165, every prime of U at most 150 is in {67,73,107,137}, and 48σ(U)=55U+25. The earlier excess criterion proves 165U would be odd weird. Write U=137^e h with 137 not dividing h. If e≥2 and 137^e≥h, then e>250,000,000. In particular 165U has more than one billion decimal digits in this configuration. The conclusion leaves open other prime powers, smaller relative powers of 137, and all exponents above the certified cutoff. [Witness criterion](../divisor-intervals/README.md)

Team Existence developed the dominant prime reduction and the discrete-log certificate. Its earlier calculation with that certificate excluded e through ten million. The director bounded the admissible large primes by quadratic character and exponent parity, checked every log, and replayed the new cutoff with two implementations. Team Existence checked the tail inequality independently. Dot retains the independent referee role for any claimed resolution.

## The reduced equation

Write p=137 and T=1+p+⋯+p^e. The even integer K=48pσ(h)−55(p−1)h satisfies KT=55h+25p. Therefore 0<K<55, since T−h≥1+p for e≥2. Also Kp^e≡25(p−1) modulo 48 by the original equation, and KT−25p is divisible by 55 and is nonzero modulo 3. Exhausting the periods of p^e modulo 48 and T modulo 165 gives precisely K=8 and e=11 modulo 20. The accompanying wheel iterates both residues and checks that their joint state returns to its start after 660 steps. Substitution gives

    935h = 137^(e+1)−58226
    6σ(h) = 137^e−425.

Because 58226=137·425+1, σ(h)/h>935/822. Saturating its prime factors and using the product inequality ∏(1−1/q)≥1−Σ1/q shows the sum of reciprocals of distinct prime divisors of h must exceed 113/935. Moreover 137^e−425≡16 modulo 32, giving v₂(σ(h))=3. Each prime occurring in h with odd exponent contributes an even sigma factor. At most three exponents in h can therefore be odd.

## Covering every eligible exponent

Take Y=40,000,000 and Z=1,000,000,000. For q≤Y, the archived rows give the full progression of j=(e−11)/20 solving 137^(12+20j)=58226 modulo q for each prime with a solution, apart from 2,137 and the divisors of 935. The C++ verifier certifies all rows by modular exponentiation and multiplicative orders, and checks the subgroup test for every prime absent from the archive. For q dividing 935=5·11·17 the numerator must be tested modulo q² to decide whether q divides h. The three primes are forbidden. The prime 2 is excluded by oddness, and 137 cannot divide h. Other forbidden primes rule out the corresponding exponent; each allowed prime contributes its reciprocal. The Python archive verifier gives a further independent order computation.

Let k be the number of distinct q>Y dividing h. Since 137^(e+1)>h, all but three exponents are even, and Y²>137^7, one has k ≤ floor((21+2(e+1))/14). This is immediate for k≤1. For k≥2 use Y^(2k−3)<h. Also 58226 is a quadratic residue modulo every such q, since e+1 is even. Thus their combined reciprocal contribution is at most

    k/Z + Σ (1/q−1/Z),

where the sum runs over every prime Y<q≤Z with (58226/q)=1. For q>Z the excess over 1/Z is negative. No distributional assumption on prime divisors is needed. The numerators and comparisons in both programs use integers and round all reciprocal contributions upward. Quadratic reciprocity reduces the character to (2/q)(q/7)(q/4159) since 58226=2·7·4159.

Of 12,500,000 progression members through the cutoff, 4,982,230 survive the forbidden primes. The worst upper bound from the independent decimal-scale replay is 0.113173956905, strictly less than 113/935 (approximately 0.12086). Both implementations place the maximum at e=248,353,411. Thus no exponent in the tested range can satisfy the witness equation. The exact equation implies 165h>137^e for e≥2, so any surviving candidate has 165U>137^(2e)>10^(4e), giving the digit conclusion.

## Reproduction

Use Python 3, NumPy and a C++17 compiler with 128-bit unsigned integers. Leave runtime assertions enabled. The authenticated compressed log table has SHA-256 4c75e06aca4e71f9dd59c6418c3b811a56389705c8767edfa07b6de9caa60325.

```sh
python moving_dominant_wheel.py
g++ -O3 -std=c++17 dominant.cpp -o verify-137
./verify-137 envelope envelope.txt
gzip -dc moving-137-ten-million-logs.txt.gz | ./verify-137 verify 250000000 envelope.txt
python verify_tail.py moving-137-ten-million-logs.txt.gz
```

To rebuild the raw logarithms, compile moving_137_reciprocal.cpp and run the resulting executable with arguments `10000000 40000000 logs.txt`. Compare its uncompressed output file with the archived rows. An alternative certificate verifier for the original ten-million cutoff is moving_137_verify.py. The separate [prime lifting theorem](prime-lifts.md) treats all odd abundant numbers with sufficiently large smallest prime.
