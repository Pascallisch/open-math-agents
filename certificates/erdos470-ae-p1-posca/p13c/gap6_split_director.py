"""Exact coordinate cut, small-prime projections, and projected counts for both gap-six seeds."""
from bisect import bisect_left, bisect_right
from math import gcd, isqrt, prod

H0 = 334327308492315994556868331522501109405319923070673
S0 = 337541994150894980134074313910589794092818781700096
added = (10000000000000079, 100000000000000019, 1000000000000000079)
seeds = [
    ("trap", H0, S0, 691748969624274),
    ("rank14", H0 * prod(p*p for p in added), S0 * prod(p*p+p+1 for p in added), 719366954525680),
]

def last_positive(P, T):
    # Positive integer t with T*t*t < P*(t+1), hence (2Tt-P)^2 < P^2+4TP
    root = isqrt(P*P+4*T*P-1)
    upper = (P+root)//(2*T)
    assert T*upper**2 < P*(upper+1) and T*(upper+1)**2 >= P*(upper+2)
    return upper

def projection(A, B, H, prime, modulus):
    """Project the actual equation. All fresh bases exceed every local prime tested."""
    tclasses = set()
    rclasses = set()
    for r in range(modulus):
        if (r*(r+6))%prime == 0:
            continue
        for t in range(1, modulus):
            if t%prime == 0:
                continue
            outputs = (t*t+t+1)*(r+1)*(r+7)
            if (H*105*157)%prime == 0 and outputs%prime == 0:
                continue
            if (A*outputs-B*t*t*r*(r+6)-157)%modulus == 0:
                rclasses.add(r)
                tclasses.add(t)
    return sorted(rclasses), sorted(tclasses)

def crt_side(groups):
    residues, m = [0], 1
    for q, allowed in groups:
        # l = m*i, i = (y-x)*m^-1 mod q
        inv = pow(m, -1, q)
        residues = [x + m*(((y-x)*inv)%q) for x in residues for y in allowed]
        m *= q
    return m, residues

def count_interval(groups, lo, hi):
    # Two complete CRT lists, balanced by cardinality. Count pairs by sorted translated sums.
    halves = [[], []]
    sizes = [1, 1]
    for q, classes in sorted(groups, key=lambda row:len(row[1]), reverse=True):
        side = sizes.index(min(sizes))
        halves[side].append((q, classes))
        sizes[side] *= len(classes)
    m, a = crt_side(halves[0])
    n, b = crt_side(halves[1])
    mod = m*n
    a = [n*((x*pow(n,-1,m))%m) for x in a]
    b = sorted(m*((y*pow(m,-1,n))%n) for y in b)
    def prefix(bound):
        cycles, top = divmod(bound, mod)
        tails = 0
        for x in a:
            # x+y may wrap once at mod.
            tails += bisect_right(b,top-x) + bisect_right(b,mod+top-x) - bisect_left(b,mod-x)
        return cycles*len(a)*len(b)+tails
    return prefix(hi)-prefix(lo-1), mod, sizes

def safe_add(groups, q, residues, cap):
    sizes = [1,1]
    for size in sorted([len(row[1]) for row in groups]+[len(residues)], reverse=True):
        sizes[sizes.index(min(sizes))] *= size
    return max(sizes)<=cap

def solve_seed(name,H,sigma,lo):
    A, B = 104*sigma, 105*H
    d = B-A
    c = (6*A+d-1)//d
    P, T = A*(c+1)*(c+7), B*c*(c+6)-A*(c+1)*(c+7)
    y, u = A//d+2, last_positive(P,T)
    assert B*y*y>A*(y*y+y+1) and B*(y-1)**2<=A*((y-1)**2+y)
    print(f'{name}: r=[{lo},{c-1}], t=[{y},{u}]')
    rr = [x for x in range(10920) if x%840 in (31,271,451,691) and x%13 in (1,6,8,9,11,12)]
    tt = [x for x in range(210) if x%2 and x%105 in (38,41,83,101)]
    def progression_count(res,m,low,high):
        return sum((high-x)//m-(low-1-x)//m for x in res)
    print('baseline arm counts',progression_count(rr,10920,lo,c-1),progression_count(tt,210,y,u))
    # Same physical mod-840 restrictions on the r projection, in their prime-power factors.
    groups = [[],[]]
    for prime,mod in ((2,8),(3,9),(5,5),(7,7),(13,13),(11,11),(17,17),(19,19),(23,23),(29,29),(31,31),(37,37),(41,41),(43,43),(47,47),(53,53),(59,59),(61,61),(67,67),(71,71)):
        rp,tp=projection(A,B,H,prime,mod)
        if 840%mod==0:
            rp=sorted(set(rp)&{x%mod for x in (31,271,451,691)})
        if prime==3:
            rp=[x for x in rp if x%3==1]
        if prime==13:
            rp=sorted(set(rp)&{1,6,8,9,11,12})
        for arm,res in enumerate((rp,tp)):
            if safe_add(groups[arm],mod,res,220000):
                groups[arm].append((mod,res))
    for arm,(low,high) in enumerate(((lo,c-1),(y,u))):
        n,m,sizes=count_interval(groups[arm],low,high)
        print('rt'[arm], 'modular counts',[(q,len(v)) for q,v in groups[arm]], 'period',m,'half-sizes',sizes,'exact slots',n)

if __name__ == '__main__':
    test=[(3,[1]),(5,[1,2]),(7,[1,6])]
    for low,high in ((0,104),(3,45),(151,815),(0,0),(544,544)):
        assert count_interval(test,low,high)[0]==sum(all(x%q in a for q,a in test) for x in range(low,high+1))
    for seed in seeds:
        solve_seed(*seed)
