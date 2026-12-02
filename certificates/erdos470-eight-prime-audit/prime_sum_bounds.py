"""Monotone integer bounds in the last prime-sum alternatives."""
from math import prod

M = 815634435
S = 2*M-6


def D(coords):
    return 2*M*prod(coords)-S*prod(v+1 for v in coords)


def bounds():
    x0,y0 = M-4,M+26
    xhi,yhi,ahi = 864422822,917238237,1729262352
    x=xhi+1
    assert D([x,x+2,2*x-5,M+2*x-2,M+2*x]) >= 0
    y=yhi+1
    total=x0+y
    assert D([x0,y,total-7,M+total-4,M+total-2]) >= 0
    a=ahi+1
    x=(M+a)//3+1
    assert D([x,a+1-x,a-2,M+a+1,M+a+3]) >= 0
    q=x0+y0
    low=[x0,y0,q-7,M+q-4]
    d=D(low)
    assert d>0
    whi=(S*prod(p+1 for p in low)-1)//d
    assert whi==4893805406
    ehi=max(e for e in range(M+ahi-36,M+ahi+1) if e%36 in (6,30))
    zhi=ahi+8
    # The ordered pair t,w has t strictly below the two-equal diagonal.
    base=[x0,y0,q-7]
    lo,hi=M+q-4,whi
    while lo+1 <hi:
        t=(lo+hi)//2
        if D(base+[t,t+2])<0:lo=t
        else:hi=t
    thi=lo
    ceiling=M*xhi*yhi*zhi*thi*whi
    print('x,y,z,t,w upper bounds',xhi,yhi,zhi,thi,whi)
    print('maximum a',ahi,'maximum eligible E',ehi,'n <=',ceiling)


if __name__ == '__main__':
    bounds()
