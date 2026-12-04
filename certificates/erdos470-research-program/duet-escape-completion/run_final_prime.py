"""Check all possible last prime *values* over the stated preceding supports."""
from collections import Counter
from hashlib import sha256
from itertools import combinations
from math import prod
from pathlib import Path
from subprocess import run
import sys
from escape_inputs import SIGMA,primes
from sympy import isprime


def prefixes():
    rows={}
    for c,window in [(315,60),(1155,15),(1365,15)]:
        S=SIGMA[c]
        for q in primes(S-c-4,S-c+window):
            if c%q==0:continue
            followers=[r for r in primes(q+1,q+300) if c%r]
            for length in range(3):
                for tail in combinations(followers,length):
                    exterior=(q,)+tail
                    h=c*prod(exterior)
                    sigma=S*prod(r+1 for r in exterior)
                    if sigma<2*h:
                        assert h not in rows
                        rows[h]=(c,exterior,sigma)
    return rows


def input_text(rows):
    return ''.join(f'{c} {len(ps)} '+' '.join(map(str,ps))+'\n' for c,ps,_ in rows.values())


def scan(binary):
    rows=prefixes()
    data=input_text(rows)
    out=run([binary],input=data,text=True,capture_output=True,check=True).stdout
    print('input, output sha256',sha256(data.encode()).hexdigest(),sha256(out.encode()).hexdigest())
    controls=Counter()
    largest=0
    visited=set()
    pending=0
    examples=[]
    for line in out.splitlines():
        v=line.split()
        h=int(v[1])
        c,ps,S=rows[h]
        if v[0]=='R':
            b,E=map(int,v[2:])
            assert E==S-b*(2*h-S)>0 and b>ps[-1]
            pending+=1
            if isprime(b):
                examples.append((h,b,E))
        elif v[0]=='T':
            b,a,e,trivial,certified=map(int,v[2:])
            deficit=2*h-S
            assert b>ps[-1] and h%b and S<b*deficit<2*h
            assert e==S*((b**(a+1)-1)//(b-1))-2*h*b**a
            if isprime(b):
                controls['higher first crossings at a prime']+=1
                controls['higher first crossings certified by core alone']+=trivial
                controls['largest first crossing exponent']=max(a,controls['largest first crossing exponent'])
                if not certified:examples.append((h,b,a,e))
        elif v[0]=='P':
            last,upper,tested,failed=map(int,v[2:])
            assert pending==failed and h not in visited
            assert last==ps[-1] and upper==(S-1)//(2*h-S)
            visited.add(h)
            controls['prefixes']+=1
            controls['abundant integer range nonempty']+=int(last<upper)
            controls['integer last bases requiring second layer']+=tested
            controls['unrepresented composite or prime bases']+=failed
            pending=0
            largest=max(largest,upper)
        else:raise ValueError(line)
    assert not pending and visited==rows.keys()
    print(dict(controls),'largest abundance ceiling',largest,'unrepresented prime bases',examples[:12])
    if examples:
        Path(__file__).with_name('ALERT.json').write_text(__import__('json').dumps(examples))
        raise SystemExit(2)


if __name__=='__main__':
    if sys.argv[1]=='--inputs':
        sys.stdout.write(input_text(prefixes()))
    else:
        scan(sys.argv[1])
