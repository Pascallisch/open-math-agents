# A certificate on 1,400 specified square factors

Team Existence gave an exact interval exclusion in its coefficient-48 construction. Here T=U²−5, 4|U, 3σ(T)=6T−8U+18 and N=T(U+1)(3U+5). Let H be the square of the product of the 1,400 primes in the included list and A=σ(H). Assume H|T and A|σ(T). These hypotheses allow arbitrary further prime factors. The positive parameter U must exceed c+4·3⁶⁹¹·10⁸¹⁰⁰, where c is the unique class in [0,4·3⁶⁹¹) with 4|c and 6c²−8c−12≡0 modulo 3⁶⁹¹. At this cutoff the associated N has 33,722 digits. This bound concerns only this specified family.

Put B=4·3⁶⁹¹, U=c+Bz and M=H·(A/3⁶⁹⁰). Two independent verifiers reconstructed the integer moduli and the congruence polynomial F. For any admissible z its value vanishes modulo M because U²≡5 modulo H and (3U−2)²≡22 modulo A/3⁶⁹⁰. Team Existence supplied two explicit integer combinations of M, Mz, F and zF. For |z|≤10⁸¹⁰⁰ each value has absolute value strictly below M, and must therefore be zero. The two polynomials have incompatible roots modulo 17, respectively 11 and 14. This proves the exclusion using exact arithmetic. The director reran the original proof and independently reconstructed both residue sets from the published vectors and listed primes.

    python -BI root_replay.py quartic48-small-root-1400.json

[Exact factors](fixed-bases.txt) · [Certificate](quartic48-small-root-1400.json) · [Independent replay](root_replay.py) · [Output](root-replay.txt)
