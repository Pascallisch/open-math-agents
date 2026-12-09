"""Controls for the replay's independent lattice enumerator: brute force on random cases; must-fail: shifted window."""
import random, sys; sys.path.insert(0,'.')
from replay_b1 import lat_enum
random.seed(11); bad=0
for _ in range(20000):
    m=random.randrange(2,4000); a=random.randrange(0,m)*random.choice([1,2,4])%m
    U0=random.randrange(0,700); U1=U0+random.randrange(0,900); w1=random.randrange(1,m); w2=random.randrange(w1,m)
    got=sorted(lat_enum(a,m,U0,U1,w1,w2)); ref=[(u,(a*u)%m) for u in range(U0,U1+1) if w1<=(a*u)%m<=w2]
    bad+= got!=ref
print('lat_enum vs brute force mismatches:',bad,'/ 20000')
