"""Check the literal digits and endpoint-coverage details of the close-pair proof."""
H = 7342932460058674499064847886545578558309897230761555231105065
coins = (1, 3, 5, 7, 9, 15, 21, 35, 45, 63, 105, 315, 317, 951)
prefix = 0
digits = {0}
for c in coins:
    assert H % c == 0 and c <= 2*prefix+1
    prefix += c
    digits |= {c+x for x in digits}
assert prefix == 1892 and H % 1951 == 0 and H % 9 == 0
assert {a+b for a in digits for b in digits} == set(range(2*prefix+1))
assert {a-b for a in digits for b in digits} == set(range(-prefix,prefix+1))
for d in (6, 18, 30):
    assert H % (d//2) == 0
    assert H//(d//2) % 317 == 0 and H//(d//2) > 317
    assert 3784 >= 954-1 and 997-d >= 954-1
    assert 1951 + 954 <= H - d - 954 + 1
    assert H - d - 954 - 954 + 1 == H - d - 1907
print('14 physical coins, exact two-copy intervals, and offsets for d=6,18,30 checked')
