def floor_sum(n, m, a, b):
    """sum_{i=0}^{n-1} floor((a*i + b)/m), n >= 0, m >= 1, a >= 0, b >= 0 (AtCoder algorithm)."""
    ans = 0
    while True:
        if a >= m:
            ans += (n - 1) * n // 2 * (a // m); a %= m
        if b >= m:
            ans += n * (b // m); b %= m
        y_max = a * n + b
        if y_max < m: return ans
        n, b = divmod(y_max, m)
        m, a = a, m
def count_in(N, m, A, B, lo, hi):
    """#{0 <= i < N : (A*i + B) mod m in [lo, hi]}, 0 <= lo <= hi < m, A, B >= 0."""
    if N <= 0 or lo > hi: return 0
    return floor_sum(N, m, A, B - lo + m) - floor_sum(N, m, A, B - hi - 1 + m)
def list_in(N, m, A, B, lo, hi):
    """All i in [0,N) with (A i + B) mod m in [lo,hi], by bisection on count (for small counts)."""
    out = []
    def rec(a0, n):
        c = count_in(n, m, A, (B + A*a0) % m, lo, hi)
        if c == 0: return
        if n == 1: out.append(a0); return
        h = n // 2; rec(a0, h); rec(a0 + h, n - h)
    rec(0, N); return out
if __name__ == "__main__":
    import random
    random.seed(1)
    for _ in range(3000):
        m = random.randint(1, 60); N = random.randint(0, 80); A = random.randint(0, 200); B = random.randint(0, 200)
        lo = random.randint(0, m-1); hi = random.randint(lo, m-1)
        br = [i for i in range(N) if lo <= (A*i+B) % m <= hi]
        assert count_in(N, m, A, B, lo, hi) == len(br), (N, m, A, B, lo, hi)
        assert list_in(N, m, A, B, lo, hi) == br
    print("floor_sum / count_in / list_in agree with brute force on 3000 random cases")
