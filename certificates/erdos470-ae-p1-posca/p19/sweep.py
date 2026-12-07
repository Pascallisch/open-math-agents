import json, sys, time
from math import gcd, prod
from endpoints import seed, u_ok
from solver import solve
from gmpy2 import is_prime, next_prime, mpz
P=[967,1303,1423,1447,1627,631]
Gb,Sb=seed(P); Ab=104*Sb; Bb=105*Gb
E=json.load(open('endpoints.json'))
LIM=int(sys.argv[1]) if len(sys.argv)>1 else 0
stats=dict(u_integers=0,u_supported=0,e_tested=0,t_tested=0,hits=0,genuine=0); hits=[]
T0=time.time()
log=open('sweep.log','w')
for row in E['rows']:
    r=row['r']; lo=row['u_lo']; hi=row['u_hi']
    if LIM: hi=min(hi,lo+LIM)
    stats['u_integers']+=hi-lo+1
    u=int(next_prime(lo-1))
    while u<=hi:
        if u_ok(u,P,r):
            stats['u_supported']+=1
            A=Ab*(u+1); B=Bb*u
            o,s=solve(A,B,r)
            assert o is not None
            stats['e_tested']+=s['e_tested']; stats['t_tested']+=s['t_tested']
            for x in o:
                stats['hits']+=1
                t,a,e=x['t'],x['a'],x['e']
                G=Gb*u; Q=G*mpz(t)**a*mpz(r)**e
                sig=Sb*(u+1)*((mpz(t)**(a+1)-1)//(t-1))*((mpz(r)**(e+1)-1)//(r-1))
                eq=104*sig==105*Q+157
                genuine= eq and is_prime(t) and t not in P+[317,u,r] and gcd(int(Q),int(sig))==1 and gcd(int(sig),105*157)==1
                stats['genuine']+=genuine
                rec=dict(r=r,u=u,t=t,a=a,e=e,equation=bool(eq),t_prime=bool(is_prime(t)),genuine=bool(genuine))
                hits.append(rec); log.write(json.dumps(rec)+"\n"); log.flush()
        u=int(next_prime(u))
    print('row r',r,'done',stats,round(time.time()-T0,1),'s',flush=True)
json.dump(dict(stats=stats,hits=hits,secs=round(time.time()-T0,1)),open('sweep_result.json' if not LIM else 'sweep_pilot.json','w'),indent=1)
print('FINAL',stats,'hits',hits)
