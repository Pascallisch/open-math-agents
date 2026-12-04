"""Independent brute-force control for lowdef.c: odd m <= 2*10^5 (all) and odd k <= 3000 (m = k^2) with 2m - sigma(m) in 1..5."""
import subprocess
from sympy import divisor_sigma
A = sorted(m for m in range(1, 200001, 2) if 1 <= 2 * m - int(divisor_sigma(m)) <= 5)
B = sorted(k for k in range(3, 3001, 2) if 1 <= 2 * k * k - int(divisor_sigma(k * k)) <= 5)
out = subprocess.run(['./lowdef', '200000', '3000'], capture_output=True, text=True).stdout.split('\n')
cA = sorted(int(l.split()[1][2:]) for l in out if l.startswith('A '))
cB = sorted(int(l.split()[1][2:]) for l in out if l.startswith('B '))
print('brute A', A, 'C A', cA, 'agree', A == cA)
print('brute B', B, 'C B', cB, 'agree', B == cB)
# planted: the same sieve in even-inclusive form must recover known even deficiency-2 numbers 10, 136, 32896 (OEIS A191363)
ev = [m for m in range(2, 40001, 2) if 2 * m - int(divisor_sigma(m)) == 2]
print('even deficiency-2 up to 40000 (brute):', ev)
