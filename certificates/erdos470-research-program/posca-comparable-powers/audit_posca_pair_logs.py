"""Compare the GMP h-first reconstruction to Posca's signed per-prime logs and four plants."""
from fractions import Fraction
from math import gcd,isqrt,prod
from pathlib import Path
import hashlib,json,re,subprocess
root=Path(__file__).resolve().parent
repo=root
sha='2a94696730b20d023b4dd104d981bab1251a380f'
base='certificates/erdos470-pair-posca/'
def get(f):return subprocess.check_output(['git','-C',str(repo),'show',sha+':'+base+f])
def prime(n):return all(n%d for d in range(2,isqrt(n)+1))
P=[p for p in range(3,1001,2) if prime(p) and (p>150 or p in (67,73,107,137))]
sat=[48*prod(P[:k])-55*prod(p-1 for p in P[:k]) for k in (21,22)]
assert sat[0]<0<sat[1]
rows=[]
for z,fn in [('400-200-0','s400_200.txt'),('400-200-20','s400_200_L20.txt'),('1000-120-20','s1000_120_L20.txt')]:
    raw=get('runs/'+fn);progress=[tuple(map(int,v)) for v in re.findall(rb'PROGRESS p=(\d+) .*?\(x,y\)_tested_so_far=(\d+)',raw)]
    mine=[tuple(map(int,row.split())) for row in (root/f'audit-posca-pair-{z}.tsv').read_text().splitlines()]
    assert progress==mine;assert b'candidates=0 solutions=0 unresolved=0' in raw
    summary=(root/f'audit-posca-pair-{z}.txt').read_text().strip()
    assert 'within_h_cap 0 within_rank 0' in summary
    rows.append(dict(arguments=z,external_progress_rows=len(mine),last=mine[-1],log_sha256=hashlib.sha256(raw).hexdigest(),independent=summary))
def geom(p,a):return (p**(a+1)-1)//(p-1)
def allpow(p,lo,hi):
    x=p;out=[]
    while x<=hi:
        if x>=lo:out.append(x)
        x*=p
    return out
controlraw=get('runs/control.txt').decode();controls=[]
for p,a,q,b,h,lam in [(3,7,7,5,715,1),(67,3,73,3,23707,1),(5,9,13,6,24871,1),(67,2,73,2,23707,10)]:
    x,y=p**a,q**b;A=10**6;s=sum(i for i in range(1,h+1) if h%i==0)
    U=x*y*h;sU=s*geom(p,a)*geom(q,b);B=A*sU//U;C=A*sU-B*U;D=A*s*p*q-B*(p-1)*(q-1)*h
    mod=A*geom(p,a)*geom(q,b);g=gcd(B*x*y,mod)
    assert C%g==0
    d=mod//g;h0=(-C//g*pow(B*x*y//g,-1,d))%d
    hp=[v for v in range(h0 if h0 else d,lam*min(x,y)+1,d)]
    assert hp==[h]
    assert f'A={A} B={B} C={C} candidates=[({D}, {s}, {h})] recovered=True' in controlraw
    H=10**len(str(max(x,y)));low=(h+lam-1)//lam
    count=len(allpow(p,low,H))*len(allpow(q,low,H))
    controls.append(dict(p=p,a=a,q=q,b=b,h=h,lam=lam,s=s,D=D,B=B,C=C,rows=count))
assert [x['rows'] for x in controls]==list(map(int,re.findall(r'pairs tested=(\d+)',controlraw)))
out=dict(sha=sha,program_sha256=hashlib.sha256(get('pair_dominant.py')).hexdigest(),saturated_signed_differences=sat,rows=rows,controls=controls)
(root/'audit-posca-pair-dominant.json').write_text(json.dumps(out,indent=2)+'\n')
print([v['last'] for v in rows],len(controls))
