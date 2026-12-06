"""Independent least-exponent split; use the correct sign in the last step."""
from fractions import Fraction
from math import isqrt,prod


def sig(p,e):return (p**(e+1)-1)//(p-1)


def terminal(H,S,p,e0,step):
    rhs=4*(p-1)-S
    den=2*H*(p-1)-p*S
    assert den != 0 # modulo p this is -2H, a unit on our supports
    z,rem=divmod(rhs,den)
    if rem or z<1:return []
    e=0;q=z
    while q%p==0:
        e+=1;q//=p
    if q==1 and e>=e0 and (e-e0)%step==0:
        assert 2*H*z-S*sig(p,e)==4
        return [H*z]
    return []


assert terminal(1,1,5,1,1)==[5], 'positive control for sign'
assert (1-4*(5-1))//(2*(5-1)-5)==-5


def solve(q,r):
    visited=last=0
    hits=[]

    def round_up_floor(e,x,s):return x+s*max(0,(e-x+s-1)//s)

    def rec(H,S,box):
        nonlocal visited,last
        visited+=1
        if S>=2*H:return
        if len(box)==1:
            last+=1;hits.extend(terminal(H,S,*box[0]));return
        cap=Fraction(S,H)*prod(Fraction(p,p-1) for p,x,s in box)
        assert cap!=2
        M=1
        while True:
            floors=[round_up_floor(M,x,s) for p,x,s in box]
            n=H*prod(p**e for (p,x,s),e in zip(box,floors))
            if cap<2:
                if (2-cap)*n>4:break
            elif S*prod(sig(p,e) for (p,x,s),e in zip(box,floors))>=2*n:
                break
            M+=1
        # Pair the least actual exponent below M with its first base position.
        for j,(p,x,s) in enumerate(box):
            for e in range(x,M,s):
                nxt=[(q,round_up_floor(e+(i<j),y,t),t) for i,(q,y,t) in enumerate(box) if i!=j]
                rec(H*p**e,S*sig(p,e),nxt)

    rec(1,1,[(3,2,2),(5,2,2),(q,2,2),(r,1,4)])
    return visited,last,hits


def prime(p):return p>1 and all(p%d for d in range(2,isqrt(p)+1))


supports=[(q,r) for q in (17,19,23) for r in range(37,16*(q-1)//(q-16)+1)
          if prime(r) and r%12==1 and r%5!=4]
nodes=ends=0
for q,r in supports:
    n,k,h=solve(q,r);assert not h,(q,r,h)
    print(q,r,n,k,h);nodes+=n;ends+=k
assert len(supports)==12 and nodes==185 and ends==28
print('positive sign control: d(5)=4; zero solutions on the 12 supports')
