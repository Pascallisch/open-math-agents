from math import isqrt


def primes(n):
    sieve = bytearray(b'\x01') * (n + 1)
    sieve[:2] = b'\x00\x00'
    for p in range(2, isqrt(n) + 1):
        if sieve[p]:
            sieve[p * p::p] = bytes((n - p * p) // p + 1)
    return [p for p in range(n+1) if sieve[p]]


def geometric(t, length, m):
    return sum(pow(t, j, m) for j in range(length)) % m


Q = {1, 3, 4, 5, 9}
for z in range(1, 8, 2):
    got = [l for l in range(1, 8, 2) if geometric(z,l,8) in {1,3} and geometric(-z,l,8) in {1,7}]
    print("mod 8", z, got)
    assert got == {1:[1,3],3:[1],5:[1],7:[1,7]}[z]
for z in range(2,10):
    pairs = [(geometric(z,l,11), geometric(-z,l,11)) for l in [1,3,7,9]]
    print("mod 11", z, pairs)
    assert [i for i,(x,y) in enumerate(pairs) if x in Q and y in Q] == [0]
pr = primes(10000)
good = []
for t in pr:
    if t % 24 != 19 or t % 5 not in (1,4) or t % 11 in (0,10):
        continue
    if all(pow(2,(u-1)//2,u)==1 and pow(11,(u-1)//2,u)==1
           for u in pr if 2<u<=t+1 and (t+1)%u==0):
        good.append(t)
print("eligible t through 10000",good)
assert good == [1051,2011,2971,6691]
assert next(l for l in pr if l%8==1 and l%11 in Q) == 89
