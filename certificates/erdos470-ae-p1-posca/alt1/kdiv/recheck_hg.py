"""Re-check existing HG covers with the independent checker: b=1 k=1..1000 over [p1,qmax] (run_b1), and the role-2 covers."""
import sys, json; sys.path.insert(0,'.')
from hgcert import cover_cert; from check_hg import check; from kdiv import setup
b=1; A,s,D,p1,qmax,L=setup(b); A,s,D=int(A),int(s),int(D); bad=[]; found=[]; nint=0
for k in range(1,1001):
    c=cover_cert(2*A*s-D*k,D,A,p1,qmax); v=check(c,(1,k)); nint+=len(c['intervals'])
    if not v.startswith('VALID'): bad.append((k,v))
    if c['found']: found.append((k,c['found']))
print('b=1 k<=1000: invalid',bad,'found',found,'intervals',nint,flush=True)
for r in json.load(open('role2.json')):
    A,s,D,p1,qmax,L=setup(r['b']); A,s,D=int(A),int(s),int(D)
    for (K,lo,hi,Rlo,Rhi) in r['boxes']:
        vs=[check(cover_cert(2*A*s-D*k,D,A,Rlo,Rhi)) for k in range(1,r['K0']+1)]
        print('role2 b=%d pair=%s: %d/%d VALID([]), others %s'%(r['b'],r['pair'],vs.count('VALID([])'),len(vs),[v for v in vs if v!='VALID([])']),flush=True)
