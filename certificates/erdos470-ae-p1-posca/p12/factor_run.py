import sys, time, flint
from params import cases, derived
name, bits = sys.argv[1], int(sys.argv[2])
L = derived(*cases[name])['L']
t = time.time(); f = flint.fmpz(L).factor_smooth(bits)
print(name, bits, round(time.time()-t, 1), [(int(a), e) for a, e in f], flush=True)
