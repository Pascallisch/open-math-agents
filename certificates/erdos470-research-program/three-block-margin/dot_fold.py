"""Direct proper-divisor and shifted-layer checks for Dot's cofactor fold."""
from window import divisors

def sums(weights):
    bits = 1
    for d in weights:
        bits |= bits << d
    return bits

def interval(bits, low, high):
    width = high - low + 1
    return (bits >> low) % (1 << width) == (1 << width) - 1

if __name__ == "__main__":
    ds = divisors(1365)[:-1]
    hits = sums(ds)
    assert sum(ds) == 1323 and interval(hits, 3, 1320)
    values = [v for v in range(1324) if hits >> v & 1]
    assert max(b-a for a,b in zip(values,values[1:])) == 2
    assert 659*2 == sum(ds)-2*3+1
    assert interval(sums(ds+[659*d for d in ds]),3,873177)
    assert interval(sums(divisors(105)[:-1]),18,69)
    assert not sums(divisors(105*89)[:-1]) >> 88 & 1
    print("Equality at cofactor 659 and missing 88 at cofactor 89 independently confirmed.")
