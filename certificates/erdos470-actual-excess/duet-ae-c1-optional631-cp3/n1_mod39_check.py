# Check of the director's 07:22Z statement: on the optional-631 branch N1 is a noncube mod 13, the allowed classes
# mod 39 are 10,16,17,20,28,32,35,37, and (with N1 odd, checkpoint 2) N1 >= 17, Delta >= 136.
# Derivation used: Q = -157/105 = 12 (mod 13); T = Q / (317^e 631^f) mod 13; N1 = -2612925 T (mod 13);
# mod 3: sigma(T) sigma(317^e) sigma(631^f) = 53 = 2 (mod 3), sigma(317^e) = 1 (e even), sigma(631^f) = f+1 (mod 3),
# N1 = 2600351 sigma(T) (mod 3).
cubes13 = {pow(a, 3, 13) for a in range(1, 13)}
allowed = set()
for e in range(4, 400, 2):
    if e % 3 == 2: continue
    for f in range(1, 400):
        if any((f + 1) % p == 0 for p in (3, 5, 7)): continue
        T13 = (12 * pow(pow(317, e, 13) * pow(631, f, 13), -1, 13)) % 13
        n13 = (-2612925 * T13) % 13
        assert n13 not in cubes13 and n13 != 0
        sT3 = (2 * pow((f + 1) % 3, -1, 3)) % 3          # sigma(T) mod 3
        n3 = (2600351 * sT3) % 3
        r39 = next(r for r in range(39) if r % 13 == n13 and r % 3 == n3)
        allowed.add(r39)
print('cubes mod 13:', sorted(cubes13))
print('allowed N1 mod 39 over admissible (e,f) with e,f < 400:', sorted(allowed))
odd = sorted(r for r in range(1, 200) if r % 2 == 1 and r % 39 in allowed)
print('smallest odd allowed N1:', odd[:6], '-> N1 >= %d, Delta = 8 N1 >= %d' % (odd[0], 8 * odd[0]))
