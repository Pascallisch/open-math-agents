# Stage B: exact proper-divisor subset-sum bank (Python big-int bitset), h-lattice test, old-bank test.
import sys, json, time, numpy as np
def divisors(n):
    ds=[1]; x=n; p=2; fac={}
    while p*p<=x:
        while x%p==0: fac[p]=fac.get(p,0)+1; x//=p
        p+=1 if p==2 else 2
    if x>1: fac[x]=fac.get(x,0)+1
    for p,e in fac.items():
        ds=[d*p**k for d in ds for k in range(e+1)]
    return sorted(ds), fac
def bank(pd):
    b=1
    for d in pd: b|=b<<d
    return b
def bits(b,T):
    by=b.to_bytes((T+8)//8+1,'little')
    return np.unpackbits(np.frombuffer(by,np.uint8),bitorder='little')[:T+1]
def main(inp,out):
    rows={}
    for line in open(inp):
        A,r,a,C,u,D,E,g=map(int,line.split()); rows.setdefault(A,[]).append((r,a,C,u,D,E,g))
    t0=time.time(); stats=dict(seedsA=0,lattice_full=0,instances=0,h_div_u_ctrl=0,h_div_u_ctrl_fail=0,misses=0,in_bank=0)
    with open(out,'w') as f:
      for A,lst in rows.items():
        ds,fac=divisors(A); pd=ds[:-1]; sA=sum(ds); T=sA-A
        B=bits(bank(pd),T)
        hs=[h for h in divisors(lst[0][6])[0] if h>1]
        for (r,a,C,u,D,E,g) in lst:
          for h in hs:
            if not bool(B[0:T+1:h].all()): continue
            stats['lattice_full']+=1
            inb = bool(B[E]) if E<=T else False
            if u%h==0:
                stats['h_div_u_ctrl']+=1
                if not inb: stats['h_div_u_ctrl_fail']+=1
                continue
            stats['instances']+=1
            stats['in_bank' if inb else 'misses']+=1
            f.write(json.dumps(dict(A=A,fac={str(k):v for k,v in fac.items()},r=r,a=a,C=C,u=u,sigmaA=sA,D=D,T=T,h=h,E=E,E_in_old_bank=inb))+'\n')
    stats['seedsA']=len(rows); stats['sec']=round(time.time()-t0,1)
    print(json.dumps(stats))

if __name__=='__main__':
    main(sys.argv[1],sys.argv[2])
