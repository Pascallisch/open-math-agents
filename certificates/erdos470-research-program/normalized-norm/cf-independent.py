"""Independent input, root and convergent audit of Team Existence's two-prime obstruction."""
from pathlib import Path
from bisect import bisect_left
from math import gcd,prod,isqrt
import argparse,json,subprocess,sys
sys.set_int_max_str_digits(20000)
root=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument('--gp',default='gp');args=parser.parse_args()
rows=[c for c in json.loads((root/'bracket-controls.json').read_text()) if c['direction']=='deficient']
certs=root/'bracket-primecerts.dat'
certificates=certs.read_text().strip().splitlines()
def gp(inp):
    run=subprocess.run([args.gp,'-fq','-s','200000000'],input=inp+'\n',text=True,capture_output=True,check=True)
    if run.stderr:raise RuntimeError(run.stderr[:2000])
    return run.stdout.strip()
def certify():
    expected=set(p for row in rows for p in row['outputs'])
    seen=set()
    code=[]
    for line in certificates:
        c=json.loads(line)
        p=c if isinstance(c,int) else c[0][0]
        if p not in expected:continue
        seen.add(p)
        code.append(f'if(!primecertisvalid({line}),error("invalid certificate"));')
    for p in expected-seen:
        code.append(f'if(!isprime({p}),error("composite"));')
    for p in {p for row in rows for p,e in row['factors']}:
        code.append(f'if(!isprime({p}),error("composite input"));')
    assert gp('\n'.join(code)+f'\nprint({len(expected)})')==str(len(expected))
    print('certified distinct output primes:',len(expected))
def minroot(S,base,primes):
    def half(ps):
        vals=[0]
        for p in ps:
            # Signs chosen independently at each prime, using a given simultaneous root.
            term=(S//p)*pow(S//p,-1,p)*(base%p)%S
            vals=[(old+sign*term)%S for old in vals for sign in (-1,1)]
        return sorted(vals)
    k=len(primes)//2
    left,right=half(primes[:k]),half(primes[k:])
    candidates=[]
    for t in left:
        j=bisect_left(right,S-t)
        candidates.append((t+right[j%len(right)])%S if j<len(right) else t+right[0])
    return min(candidates)
def recon(a,b):
    delta=(b+1)**2-4*a
    if delta>=0 and isqrt(delta)**2==delta and (b+1-isqrt(delta))%2==0:
        yield (b+1-isqrt(delta))//2,(b+1+isqrt(delta))//2
    if b>1 and (a-1)%(b-1)==0:yield (a-1)//(b-1),a
def run(row):
    V=prod(p**e for p,e in row['factors']);S=prod(sum(p**j for j in range(e+1)) for p,e in row['factors'])
    ps=row['outputs'];E=row['target'];D=2*V-S
    assert D>0 and len(set(ps))==len(ps) and prod(ps)==S
    base=pow(row['root'],6,S);assert (2*V*base**2+E)%S==0
    least=minroot(S,base,ps);assert least>0 and (2*V*least**2+E)%S==0
    T=(2*V)//D;L=T+1
    assert S*(T*T+T+1)>2*V*T*T
    P=(4*V)//D;Q=(2*V*T)//(D*L-2*V)
    limit=max(x**4*(S*sum(x**j for j in range(5))+E*(y-1)) for x,y in ((P,Q),(Q,P)))
    assert limit<least**2
    assert 2*(P+Q-1)*(S*(P+Q)*L**6+E*(P-1)*(Q-1))<D*L**12
    quotients=json.loads(gp(f'print(contfrac({2*V}/{D}))'))
    a,b,c,d=1,0,0,1;used=below=0;possible=[]
    for k in quotients:
        a,b,c,d=k*a+b,a,k*c+d,c
        if c>P+Q-1:break
        used+=1
        if D*a>=2*V*c:continue
        below+=1
        for p,q in recon(a,c):
            if L<=p<=P and p<q<=Q:possible.append((p,q))
    assert all(p%2==0 or q%2==0 for p,q in possible)
    print('target',E,'root choices',2**len(ps),'digits of V*least^2',len(str(V*least**2)),
          'continued fractions',used,'below',below,'integer pairs in range',len(possible),'odd pairs',0)
if __name__=='__main__':
    certify()
    for row in rows:run(row)
