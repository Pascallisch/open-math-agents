"""Compare the direct formula with an independent triple enumeration on small cores."""
from complete import completions
from sympy import divisor_sigma, primerange

cores = targets = hits = 0
for h in range(3, 202, 2):
    s = int(divisor_sigma(h))
    if s >= 2*h:
        continue
    cores += 1
    table = {}
    for q in primerange(3, 2*h+1):
        if h % q == 0:
            continue
        power = q
        for b in range(1,(s*2*h).bit_length()+1):
            actual = s*int(divisor_sigma(power))-2*h*power
            if 0 < actual < s:
                table.setdefault(actual, []).append((q,b))
            power *= q
    for e in range(1,s):
        got = sorted(completions(h,s,e))
        assert got == sorted(table.get(e,[])), (h,e,got,table.get(e))
        if e == 2 and got:
            raise AssertionError(('verify candidate',h,got))
        targets += 1
        hits += len(got)
print('cofactors',cores,'(cofactor,target) pairs',targets,'prime-power completions',hits)
