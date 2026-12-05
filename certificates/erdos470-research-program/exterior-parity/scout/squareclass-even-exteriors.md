# Independent local audit: even exterior exponents

Assume N is odd weird, exactly two distinct prime bases above 31, both to even positive powers, and E=σ(N)−2N is 6, 10 or 18. Write N=d x² with d squarefree. Conditional on the independent arbitrary-parity smooth-core box cover in `../nonexistence/all-parity-core-frontier-audit.md`, the following necessary support and kernel restrictions hold:

| E | Complete 31-smooth support | Possible d |
|---|---|---|
| 6 | {3,11,13,23,29,31} | 3, 93 |
| 10 | {5,7,11,13,17,19,29,31} | 32395 |
| 18 | {3,11,13,23,29,31} | 31, 62031 |

These are upper bounds, not claims of local or global realization. Both external primes have even exponents, hence cannot divide d. The independent calculation uses the Nonexistence team's four-way cover (47,31,42 retained boxes); it does not re-prove that cover or the inherited exterior threshold. It matches the director's strengthened binary-box result, with a different partition and modular implementation.

## Local necessary conditions

For each box, enumerate all parity patterns of its fixed support. Fixed exponents determine their own parity; all parities remain possible for a free tail. If d=1, then odd N is a square and σ(N) is odd, impossible for even E.

For every fixed prime power r^e in the box, σ(r^e) divides σ(N). If a free exponent is odd, σ(r)=r+1 divides σ(r^e); include this factor once, and do not include it for free even exponents. Multiply these independently forced factors into S. For each prime power ℓ^v exactly dividing S, solve the necessary congruence

    2d x² + E ≡ 0 (mod ℓ^v).

If the box forces ℓ^h|N and ℓ divides d to exponent b∈{0,1}, write x=ℓ^k z with k=max(0,ceil((h−b)/2)). Set A=2dℓ^(2k), M=ℓ^v and g=gcd(A,M). If g∤E there is no solution; otherwise, after dividing by g, compute whether (−E/g)(A/g)^−1 is a square modulo M/g. For ℓ=2, enforce z odd because N is odd. This is necessary even if the box imposes additional restrictions on z: omitting such extra restrictions can only retain more boxes. Factorizations and prime-power square tests use SymPy's exact `factorint` and `sqrt_mod`.

Outputs are six surviving box/kernel pairs for E6, one for E10, and three for E18. Grouped by support and d these give the table above. The surviving pairs need not admit a common global x, the exterior primes, or the excess equation.

## Reproduction and controls

Run `python -BI squareclass-even-exteriors.py` from any working directory, with Python SymPy installed and the adjacent Nonexistence cover present. `squareclass-even-exteriors.out` is the recorded output. Positive and negative 2-adic square tests are included. The script checks the genuine integer 2205=3²·5·7² with σ=4446 and excess 36, both as fully fixed exponents and in a mixed free-even/free-odd box; a wrong fixed parity is rejected. It also requires that the E10 cover box (0,1,6,6,6,2,3,0,6,1), with its specified free axes, admits kernel 32395 locally. This last is a regression test of the local filter, not an actual excess-10 solution.

An initial preliminary run applied r+1 to some even-exponent free tails due to a stale loop variable, producing a false E10 exclusion. That output was withdrawn immediately; the loop was repaired, the regression test added and all results recomputed. This record does not claim independent verification of the underlying smooth-core frontier.
