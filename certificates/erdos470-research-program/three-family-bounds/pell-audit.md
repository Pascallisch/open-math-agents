# Searching the square companion equation by the divisor sum

Suppose X>1 is odd, 3∤X, and 2σ(X²)=3X²−1. If 3X²−2 is prime, this companion yields the odd weird number 3X²(3X²−2) with excess two. Write σ(X²)=sY² with s squarefree. Every prime of s is ±1 modulo 12 by the quadratic character of 3, and s≡1 modulo 12 follows from oddness and the equation. Team Existence searched the norm equation 3X²−2sY²=1 using continued fractions, then checked the actual divisor sum. The director used a different parametrization to verify it.

Let U+V√(6s) be the least positive norm-one unit greater than one with integral coefficients. A positive solution exists precisely when (U+1)/6 and (U−1)/(4s) are integral squares. Their positive square roots x₀,y₀ give the minimal solution, and all positive solutions are generated from it by the recurrence

    (x,y) ↦ (Ux+2sVy, 3Vx+Uy).

To see necessity, let z₀=x₀√3+y₀√(2s) be a solution of least positive x. Its square is the unit (6x₀²−1)+2x₀y₀√(6s). If a unit ε lay strictly between 1 and z₀², z₀/ε would be between 1/z₀ and z₀. Its integral coefficients x′,y′ solve the same equation, with 0<x′<x₀ by the formula (z+1/z)/(2√3). Replacing y′ by its absolute value gives a smaller solution; y′=0 is impossible. Thus z₀² is the fundamental unit. The ratio of any two positive solutions is an integer-coefficient positive norm-one unit, and the positive units are powers of the fundamental one by elementary division. Conversely the two stated square tests give a solution directly. The recurrence or expansion of z₀ to odd powers shows x₀ divides every x.

This also explains the literature scout's strengthening of Team Existence's squareclass restriction. If s is shared by σ(X²) and σ(3^(2r)) for some r≥1, the latter equals (3·(3^r)²−1)/2. Minimal x₀ therefore divides both X and 3^r, so x₀=1 and s=1. This proof excludes every other shared squareclass at all heights. The least-divisor property is classical. [Nagell's theorem as stated by Najman, Theorem 8](https://web.math.pmf.unizg.hr/~fnajman/rmnt.pdf#page=12)

At s≤10000 the 423 admissible squarefree integers include 136 with no positive Pell solution and 97 more in which every X is divisible by 3. The remaining 190 classes include s=1. The two independent programs counted all 8804 positive points through X≤10^350 and all 4071 eligible odd, nontrivial, 3-free roots. None satisfies the required divisor sum. For each point the director's verifier tests exact block divisibility, the known partial index, and an upper index bound for the still-unfactored cofactor. No case was left pending. Five planted controls at 1,3,9,27,81 passed. The 233 insolubility or divisibility exclusions have no height cutoff. The remaining 190 classes have only the stated finite-height coverage from this computation.

[Independent minimal-unit census](check_pell_classes.py) · [Counts and digest](pell-class-check.txt) · [Team Existence's continued-fraction output](hyperperfect-output-pell-10000-350.json) · [Team Existence's program](hyperperfect_output_pell.py)

    python -BI check_pell_classes.py 10000 350
    python -B hyperperfect_output_pell.py 10000 350
