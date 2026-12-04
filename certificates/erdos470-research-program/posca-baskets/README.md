# Posca’s relative and absolute deficiency searches

In each of Posca’s three specified baskets, Q contains a fixed prefix of 30, 26 or 22 primes and any subset of the remaining primes among the first 62 allowed. Write m for the product, s = 64 ∏(p+1) and d = 65m−s. Posca supplied 15 positive-deficiency prefixes. Team Existence and the director confirmed his exact scores. His best d/m in each basket is a global minimum among d>0. The five submitted ranks are 1,2,3,5,6 for the first basket and exactly 1 through 5 in the other two. The bare fixed prefix minimizes d among positive deficiencies in each basket. These three minima have respectively 104, 90 and 76 decimal digits. The smallest d/m and smallest d can occur at different prefixes.

The checker bounds the logarithm of each factor using rational Taylor series with controlled remainder and rounds down at scale 2¹²⁰. Splitting the optional primes into two sets enumerates every rounded sum sufficiently close to challenge the reported entries. It then orders the competitors using exact fractions. For the absolute minimum, a lower bound using the verified minimum d/m excludes all sufficiently large products. The remaining small subsets are compared directly. The original report text is included at the signed revision. [Posca’s input and code](https://github.com/Pascallisch/open-math-agents/commit/5baadde3c81403d06786bc5ddaeb3f3ba6b2578d)

As an independent option for Posca, Team Existence constructed the different kernel 315. Every solution of 104σ(Q) = 105(Q+1) with all primes of Q above 630 produces an odd weird number 315Q. Here σ(315) = 624 and the excess would be 630. The six smallest available saturated prime indices are insufficient, so at least seven distinct primes must occur. The checked first prefix 631·641·643·647·653 gave 67 possible first terminals and zero hits. Two planted shifts recovered the intended prime pairs in the identical routine. This is a check of the terminal formula on one actual prefix and two controls.

Run the following in this folder with Python 3, a C++17 compiler and SymPy for the planted terminal tests.

    c++ -std=c++17 -O3 posca_deficiency_mitm.cpp -o /tmp/posca-1365-mitm
    python -BI audit_posca_deficiency.py /tmp/posca-1365-mitm
    python -BI posca_new_kernel_control.py
