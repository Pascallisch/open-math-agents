H=334327308492315994556868331522501109405319923070673
S=337541994150894980134074313910589794092818781700096
p=345874484812139
cases={'trap':(H,S),'square_seed':(H*p*p,S*(p*p+p+1))}
def derived(h,s):
    A=104*s;B=105*h;d=B-A;y=A//d+2;g=d*y-B;K=B*(A-157);T=157*d
    L=K**4+157*A*(K-T)*(K*K+T*T)
    lo=y;hi=2*y
    while g*hi**3<=K+T*hi:hi*=2
    while lo+1<hi:
        mid=(lo+hi)//2
        if g*mid**3<=K+T*mid:lo=mid
        else:hi=mid
    return dict(A=A,B=B,d=d,y=y,g=g,K=K,T=T,L=L,R=lo,xmin=g*y**3,xmax=K+T*lo)
