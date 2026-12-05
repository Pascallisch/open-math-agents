"""Generate true deficiency minima and compare two all-height exact inversions."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations,product
import json
from math import gcd,prod
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
from sympy import isprime,nextprime,primerange
from coprime_three_five_inverse import Inversion,sigma_power


SEEDS={
    'kernel3_314':(3**5*5**4,151875,142142,157,3, [(173,2),(269,2)]),
    'kernel3_2':(3**9*5**4,12301875,11529122,1,3, [(131,2),(167,2)]),
    'square_1':(3**12*5**2,26572050,24711991,1,2, [(149,2),(293,2)]),
    'square_7':(3**4*5**2,4050,3751,7,2, []),
}


def number_and_sigma(factors):
    return prod(p**e for p,e in factors),prod(sigma_power(p,e) for p,e in factors)


def last_minimum(x,k,c,sc,last):
    d=x*c-k*sc
    if d<=0:return None
    f=x*c//d
    p=int(nextprime(max(last,f)))
    while x*c%p==0:p=int(nextprime(p))
    best=(d+(d*p-x*c)*(p+1),p,2)
    if f>last and isprime(f) and x*c%f:
        t=x*c-d*f
        assert t>0
        e=2;geom=f+1
        while t*geom<d:
            best=min(best,(d-t*geom,f,e));e+=2;geom=geom*f*f+f+1
    return best


def incumbent(x,k,r):
    # This finite proposal only sets a positive upper bound. The subsequent inversion
    # proves the global minimum over all fresh primes and all positive even exponents.
    cap=105 if r==4 else 140
    exponents=[2] if r==4 else [2,4]
    best=None
    for bases in combinations([int(p) for p in primerange(3,cap+1) if x%p],r-1):
        for es in product(exponents,repeat=r-1):
            old=list(zip(bases,es));c,sc=number_and_sigma(old)
            fresh=last_minimum(x,k,c,sc,bases[-1] if bases else 2)
            if fresh:
                d,p,e=fresh
                trial=(d,old+[(p,e)])
                if best is None or trial<best:best=trial
    assert best
    return best


def evaluate(case):
    name,params=case
    x,k,kernel,lo,hi,r,local=params
    z=Inversion(x,k,hi,kernel,local=bool(local),minimum=lo).solve(r)
    return [name,params,z]


def cases_and_minima():
    rows=[]; proposals={};controls={}
    for key,(h,x,k,s,kernel,graft) in SEEDS.items():
        for r in range(6 if key=='square_7' else 5):
            rows.append((f'{key}:exact:{r}',[x,k,kernel,s,s,r,1]))
        for r in range(1,5):
            bound,old=incumbent(x,k,r);tag=f'{key}:minimum:{r}'
            proposals[tag]=[bound,old]
            rows.append((tag,[x,k,kernel,1,bound,r,0]))
        if graft:
            b,sc=number_and_sigma(graft); xx=x*b;kk=k*sc
            assert gcd(xx,kk)==1 and xx>kk
            for r in range(5):rows.append((f'{key}:planted_fixed:{r}',[xx,kk,kernel,s,s,r,1]))
    for idx,chosen in enumerate([[(7,2)],[(7,4),(17,2)],[(11,2),(13,4),(17,2)],
                                [(7,6),(19,2),(23,4)]]):
        b,sc=number_and_sigma(chosen)
        assert gcd(b,sc)==1
        x=pow(b,-1,sc)+sc
        while gcd(x,b)>1 or x%2!=idx%2:x+=sc
        k=(x*b-1)//sc
        assert x*b-k*sc==1
        key=f'shifted:{idx}';controls[key]=chosen
        rows.append((key,[x,k,1,1,1,len(chosen),0]))
    return rows,proposals,controls


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--jobs',type=int,default=1)
    parser.add_argument('--gp',default='gp');options=parser.parse_args();here=Path(__file__).parent
    cases,proposals,controls=cases_and_minima()
    with ProcessPoolExecutor(max_workers=options.jobs) as pool:out=list(pool.map(evaluate,cases))
    here.joinpath('coprime-three-five-inversion-python.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
    params=[z for _,z in cases]
    with TemporaryDirectory() as td:
        src=Path(td)/'inverse.gp';source=(here/'coprime_three_five_inverse.gp').read_text()
        certs=(here/'coprime-three-five-terminal-primes.gp.dat').read_text().strip()
        src.write_text('CASES='+json.dumps(params)+';\n'+source+'\nPC='+certs+';\n'+
           'w=3^9*5^4*17^2*311^2*811^2;for(i=1,2,if(PC[i][1][1]!=w+4*i-6 || !primecertisvalid(PC[i]),error("terminal prime")));\n')
        p=run([options.gp,'-fq','-s','200000000',str(src)],capture_output=True,text=True,check=True)
    assert '***' not in p.stderr,p.stderr
    replay=[json.loads(x) for x in p.stdout.splitlines()];assert len(replay)==len(out)
    (here/'coprime-three-five-inversion-pari.json').write_text(json.dumps(replay,separators=(',',':'))+'\n')
    minima={};target=[];planted=[]
    for (label,par,z),[par2,gp_nodes,gp_hits] in zip(out,replay):
        assert par==par2
        py_hits=json.loads(json.dumps(sorted(z['hits'])))
        assert py_hits==gp_hits,(label,py_hits,gp_hits)
        if label in proposals:
            assert py_hits
            s0=py_hits[0][0];least=[c for d,c in py_hits if d==s0]
            h,x,k,_,_,_=SEEDS[label.split(':')[0]]
            scale=2 if x==h else 1
            minima[label]=dict(true_deficiency=scale*s0,best=least,proposal=proposals[label],
                               integers=[h*number_and_sigma(c)[0] for c in least],
                               bounded_returns=len(py_hits),python_nodes=z['counts']['nodes'],pari_nodes=gp_nodes)
        elif label in controls:
            assert [1,json.loads(json.dumps(controls[label]))] in gp_hits
            planted.append([label,len(gp_hits)])
        else:
            assert not gp_hits;target.append([label,z['counts']['nodes'],gp_nodes])
    w=3**9*5**4*17**2*311**2*811**2
    d=2*w-prod(sigma_power(p,e) for p,e in [(3,9),(5,4),(17,2),(311,2),(811,2)])
    print(json.dumps(dict(target_cases=target,minima=minima,shifted_controls=planted,
                         true_terminal_control=dict(W=w,deficiency=d,terminals=[w-2,w+2],
                         excess_at_W_minus_2=2*w-d*(w-1))),indent=2))


if __name__=='__main__':main()
