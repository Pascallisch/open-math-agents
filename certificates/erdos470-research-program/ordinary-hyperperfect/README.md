# When an ordinary hyperperfect number would produce an odd weird number

A single odd 3-free integer h>1 with 2σ(h)=3h+1 would settle Erdős 470(i). Indeed σ(3h)=6h+2, and the distinct positive divisors of an odd integer cannot sum to 2. The proper divisors total 3h+2. A representation of 3h would give a representation of 2 by its complement. Conversely an odd integer of excess two divisible by exactly one power of 3 has this form.

The literature scout located Alexander Violette’s four-prime ordinary 2-hyperperfect h from June 29, 2026. It includes a factor of 3¹⁶. It disproves the proposed two-base description and supplies a positive control for the arithmetic equation. The director proved primality of every listed base by recursive Lucas certificates and checked both divisor sums. The number 3h is deficient. [Violette’s original entry](https://oeis.org/A007593/internal) · [Certificate replay](verify_violette.py) · [Output](violette-check.txt)

## A general multiplier test

Suppose c is odd and deficient, d=2c−σ(c)>0, and k=σ(c)/d is an integer at least 2. Suppose h>1 is odd, coprime to c and ordinary k-hyperperfect, meaning h−1=k(σ(h)−h−1). Then

    σ(ch)−2ch = (k−1)d = σ(c)−d.

Indeed kσ(h)=(k+1)h+k−1 and (k+1)d=2c. For the full divisor set of c, d and σ(c)−d are complements and are representable together. If d is represented then the excess is represented by divisors of c, all proper in ch, so ch is semiperfect. If d is absent and the smallest prime of h exceeds the excess, every divisor of ch at most the excess divides c; consequently ch is weird. For odd d, d divides 2c and hence c, giving an immediate representation. For even d=2u the constraint is c=u(k+1). The absence condition is also necessary for every h regardless of its least prime.

Two independent computations treat all odd c≤10000001 and every allowed k. They found 79 eligible c with even d before testing the subset sums. Exactly c=3, d=k=2 survives. Therefore the only possible weird number from this entire multiplier test in that c range, with no bound on h, would come from the 3-free 2-hyperperfect equation. The programs enumerate all 67 odd ordinary hyperperfect controls through the same bound. Of these, 50 satisfy gcd(h,k+1)=1. For example k=12 and h=697 satisfy the required coprimality at that parameter. The four k=2 inputs in this finite h range all contain 3.

Run the following commands in this directory.

```
python3 -BI hyperperfect_multiplier.py 10000001
c++ -std=c++17 -O2 check_hyperperfect.cpp -o /tmp/erdos470-hyper-check
/tmp/erdos470-hyper-check 10000001
python3 -BI verify_violette.py
```

The Python calculation sieves every odd divisor over odd multiples and tracks exact subset sums by bits. The C++ calculation enumerates complementary divisor pairs, then proves each subset decision by include/exclude recursion with a prefix sum bound. [Python output](hyperperfect-10000001-python.txt) · [C++ output](hyperperfect-10000001-native.txt)

## Reducing a large singleton prime

Team Nonexistence supplied a further necessary condition checked by the director. Let h=rz solve the 3-free equation with r a prime occurring just once. Because σ(h)≡2 modulo 3, every prime congruent to 2 modulo 3 must occur to an even exponent. Thus r≡1 and z≡1 modulo 3. Also σ(z)≡1 modulo 3. The integer D=3z−2σ(z) satisfies

    D(r+1)=3z−1,      D≡1 (mod 6).

It follows that r>(3z−1)/7−1 forces D=1, with 2σ(z)=3z−1 and r=3z−2≡1 modulo 9. Conversely any odd 3-free solution z>1 of that companion equation for which 3z−2 is prime gives a witness N=3z(3z−2). The fresh prime is coprime to z since z is odd. Te Riele studied the companion equation as a different class from ordinary hyperperfect numbers. The old positive controls z=3^a explain how the ordinary equation can be satisfied with overlapping prime 3. Team Existence has the candidate and seed-replacement work. The literature scout traced the underlying primary sources. External referee review remains open. [Te Riele, definitions and constructions](https://ir.cwi.nl/pub/2569/2569D.pdf)
