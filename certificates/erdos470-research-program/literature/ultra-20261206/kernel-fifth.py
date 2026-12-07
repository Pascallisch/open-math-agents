"""Check the fifth-root divisor construction with exact powers."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

spec = spec_from_file_location('controls',Path(__file__).with_name('kernel-spacing.py'))
controls = module_from_spec(spec)
spec.loader.exec_module(controls)
branches = {'terminal':0, 'one prime':0, 'assembled':0}
repeat_overlap = 0
for u in range(3,50001,2):
    y = 1 << (u-1).bit_length()
    l = controls.prefix_guard(u)
    occurrences = [p for p,k in sorted(controls.factors(u).items()) for _ in range(k)]
    assert all(p**5 <= l*y**2 for p in occurrences[:-1])
    w = u
    if occurrences[-1]**5 > l*y**2:
        p = occurrences.pop()
        assert p not in occurrences
        w //= p
    if w**10 < y**3:
        branches['terminal'] += 1
        assert w<u
        continue
    large = [p for p in occurrences if p**10 >= y**3]
    if large:
        d = min(large)
        branches['one prime'] += 1
    else:
        prefix = 1
        for p in occurrences:
            if (p*prefix)**10 >= y**3:
                break
            prefix *= p
        b = min(b for b in controls.divisors(prefix) if (p*b)**10 >= y**3)
        d = p*b
        repeat_overlap += int(b%p==0)
        branches['assembled'] += 1
    assert w%d==0 and d**10>=y**3 and d**15<=l**10*y**6
print('all odd roots through 50000, dyadic caps, literal prefix guards',branches)
print('assembled divisors sharing the newly appended prime',repeat_overlap)
assert all(branches.values()) and repeat_overlap
