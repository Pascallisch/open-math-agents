"""Exact small-scale sumsets for the five-gap stationary rows and width induction."""
from bisect import bisect_right

def merge(intervals):
    out=[]
    for l,h in sorted(intervals):
        if out and l<=out[-1][1]+1:
            out[-1]=(out[-1][0],max(h,out[-1][1]))
        else:out.append((l,h))
    return out

def minus(top,gaps):
    result=[];p=0
    for l,h in sorted(gaps):
        result.append((p,l-1));p=h+1
    result.append((p,top))
    return result

def has(parts, starts, x):
    i=bisect_right(starts,x)-1
    return i>=0 and x<=parts[i][1]

for gamma,v,p,u,q in [(13,5,251,5,5003),(17,5,367,5,7331),(13,7,331,5,7013)]:
    w=(p-u)//2;g=2*w-1;l=p*v;h=g*(p+1);L=gamma*v+7
    Z=(v,w-v,w,w+v,2*w-v)
    assert gamma*u+2*(L+gamma)<p and gamma*p+L<q<p*p//3
    full=minus(gamma*g,[(gamma*z-gamma+1,gamma*z-1) for z in Z])
    values=[x for l0,h0 in full for x in range(l0,h0+1)]
    base=merge((p*y+x,p*y+z) for y in values for x,z in full)
    starts=[x for x,y in base]
    holes=[H for H in range(h+1) if not has(base,starts,gamma*H)]
    assert holes==sorted(p*z-j for z in Z for j in range(1,u+1))
    lam=(0,1,3,4,7,8,9,10)
    first=merge((a0+t*q,b0+t*q) for a0,b0 in base for t in lam)
    st=[a0 for a0,b0 in first]
    assert all(has(first,st,gamma*H) for H in range(l,h+1))
    mu=[x for x in range(w//2+1) if x!=v-1]
    fs=[x for x,y in full]
    assert all(has(full,fs,gamma*x+t) for t in lam for x in mu)
    iv=merge((l+x*q,h+x*q) for x in mu)
    assert iv==[(l,h+max(mu)*q)] and iv[0][1]-l+1>=p*p
    Htop=iv[0][1]
    for a in range(1,6):
        if a>=2:
            row=merge((l+d*p**a,Htop+d*p**a) for d in range(g+1))
            assert len(row)==1
            Htop=row[0][1]
            row=merge((l+d*q*p**(a-1),Htop+d*q*p**(a-1)) for d in range(g+1))
            assert len(row)==1
            Htop=row[0][1]
        assert Htop>=g*sum(p**j for j in range(a+1)) and Htop-l+1>=p**(a+1)
        used={(0,0),(1,0),(0,1)}|{z for j in range(2,a+1) for z in ((j,0),(j-1,1))}
        assert len(used)==2*a+1 and (a,1) not in used
    print(gamma,v,w,p,u,q,'two-row normalized holes',len(holes),'lambda interval',l,h,'initial width',iv[0][1]-l+1,'exponents checked 1..5')
