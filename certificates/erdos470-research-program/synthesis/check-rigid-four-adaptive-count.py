"""Enumerate profiles admitted by the proved recurrence; counts do not certify candidates."""
from itertools import permutations

rows = [(4, 9, 17, 33), (4, 7, 17, 33), (4, 7, 13, 32), (4, 7, 13, 25)]

def count_profiles(adaptive):
    unordered_early, labeled = set(), set()
    per_row = []
    for terminal, row in enumerate(rows):
        weights = [160 if i == terminal else 101 for i in range(4)]
        prefixes = [()]
        for i, row_cap in enumerate(row):
            extensions = []
            for prefix in prefixes:
                fixed = sum(w*h for w, h in zip(weights, prefix))
                cap = (6 + fixed + sum(weights[i:]))//100 if adaptive else row_cap
                assert cap <= row_cap
                extensions.extend(prefix + (h,) for h in range(prefix[-1] if prefix else 1, cap+1))
            prefixes = extensions
        per_row.append(len(prefixes))
        for profile in prefixes:
            early = profile[:terminal] + profile[terminal+1:]
            unordered_early.add((early, profile[terminal]))
            labeled.update((v, profile[terminal]) for v in permutations(early))
    return per_row, len(unordered_early), len(labeled)

assert count_profiles(False) == ([8465, 6849, 5015, 3573], 21566, 118302)
assert count_profiles(True) == ([1545, 1370, 1101, 788], 4319, 23285)
print('Bounding boxes:', count_profiles(False))
print('With actual preceding heights:', count_profiles(True))
