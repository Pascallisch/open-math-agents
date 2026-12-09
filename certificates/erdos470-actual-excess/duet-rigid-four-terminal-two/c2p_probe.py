exec(open('jr_sharp.py').read())
from collections import defaultdict
grp = defaultdict(Fr)
for (a, b, t8, t9, th, zk), co in Et.items():
    if zk != 2: continue
    p_, q_ = a - M[0], b - M[1]
    e_ = Fr(p_ + q_) if q_ >= 0 else Fr(p_) + Fr(q_, 2)
    fac = delta**q_ if q_ >= 0 else Fr(WMAX)**Fr(-q_, 2) if q_ % 2 == 0 else Fr(math.ceil(math.sqrt(WMAX)*10**6), 10**6)**(-q_)
    grp[(-e_, q_, t8+t9+th)] += abs(co)*T**(t8 + t9 + th)*fac
top = sorted(grp.items(), key=lambda kv: -kv[1])[:12]
for k_, v_ in top: print("decay", k_[0], "q", k_[1], "taildeg", k_[2], "log10", round(math.log10(float(v_)), 2))
print("M", M, "count", len(grp))
