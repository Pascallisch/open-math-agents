from math import gcd
H=334327308492315994556868331522501109405319923070673
S=337541994150894980134074313910589794092818781700096
p=345874484812139
cases=[('trap',H,S),('square',H*p*p,S*(p*p+p+1))]
for name,h,s in cases:
    A=104*s;B=105*h;d=B-A;y=A//d+2
    x=lambda r:d*r**4-A*(r**3+r*r+r+1)
    W=lambda r:B*(A-157)+157*d*r
    assert x(y)>0 and gcd(A,d)==gcd(A-157,d)==1
    lo=y;hi=2*y
    while x(hi)<=W(hi):hi*=2
    while lo+1<hi:
        mid=(lo+hi)//2
        if x(mid)<=W(mid):lo=mid
        else:hi=mid
    R=lo
    def drop_lt_one(r):
        return W(r)*x(r+1)-W(r+1)*x(r)<x(r)*x(r+1)
    lo=y;hi=2*y
    while not drop_lt_one(hi):hi*=2
    if drop_lt_one(lo):t=lo
    else:
        while lo+1<hi:
            mid=(lo+hi)//2
            if drop_lt_one(mid):hi=mid
            else:lo=mid
        t=hi
    assert t>=y and drop_lt_one(t) and (t==y or not drop_lt_one(t-1))
    direct=t-y;inverse=W(t)//x(t)
    # Verify the resultant-based terminal implication on generic divisibility algebra.
    K=B*(A-157);D=157*d
    L=K**4+157*A*(K-D)*(K*K+D*D)
    assert gcd(L,A)==1
    for r in (y,y+1,t-1,t,t+1,R):
        X=x(r);T=d*r-B
        assert X>0
        assert (r-1)*X==T*r**4+A
        assert (T*(B*r**4-157)-B*(r-1)*X)==-W(r)
        assert ((D**4)*X-d*L)%W(r)==0
    print(f'{name} R={R} t={t} direct={direct} inverse={inverse} total={direct+inverse} gcd_L_A=1')
