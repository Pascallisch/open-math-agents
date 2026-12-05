# For the director's seed C=906465 (s=786975, g=92, L=786792, l0=1): check Theorem J2's hypotheses
# for first escaped pairs q1 in [393401, 1300000], delta = q2-q1 in [2, L], on a dense grid.
X=906465; s=786975; g=92; L=s-2*g+1; sg=s+X; l0=1
def ok(q,d):
    r=q+d; k=max(0,-(-(q-L)//d))
    if d>L or k>s-2*g: return False
    F=q*(2*g+k)+(d+1)*g; J=(1+q+r)*s-2*F+1
    return max(q-1,d-1)*X<=J and r*s>=F and q*r*(l0+1)<=sg*(1+q+r)-2*F+1 and q*r*(s-2*g)>=sg*(1+q+r)
ds=sorted(set(list(range(2,3000))+list(range(3000,L+1,251))+[L]))
qs=list(range(393401,1300001,977))+[1300000]
bad=[(q,d) for q in qs for d in ds if not ok(q,d)]
print('grid points',len(qs)*len(ds),'failures',len(bad),bad[:5])
print('F at worst corner',1300000*184+92*(L+1))
