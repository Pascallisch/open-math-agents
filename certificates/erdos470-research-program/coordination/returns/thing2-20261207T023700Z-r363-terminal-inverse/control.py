"""Thing 2: exact terminal-height inverse and literal controls."""
from math import gcd,isqrt
def valuation(n,p):
    k=0
    while n%p==0:k+=1;n//=p
    return k,n
def recover(Y,S,E,p):
    assert p>=3 and p%2 and gcd(Y,p)==1 and Y>0 and S>0 and E>0
    L=S+(p-1)*E
    d,u=valuation(L,p)
    return d if d>0 and u==2*Y-(2*Y-S)*p else None
def sigma(x):
    n=x;value=1;p=2
    while p*p<=n:
        u=1;w=1
        while n%p==0:n//=p;w*=p;u+=w
        value*=u;p+=1
    return value*(n+1) if n>1 else value
def main():
    exact=tests=0
    for Y in range(3,1000,2):
        S=sigma(Y)
        for p in (3,5,7,11,13,17,19,23,29,31,37):
            if gcd(Y,p)>1:continue
            truth={}
            for j in range(1,7):
                E=S*((p**(j+1)-1)//(p-1))-2*Y*p**j
                if E>0:
                    assert p not in (2,) and (S-E)%p==0 and recover(Y,S,E,p)==j
                    exact+=1;truth[E]=j
            for E in range(1,100):
                assert recover(Y,S,E,p)==truth.get(E)
                tests+=1
    print(exact,"planted positive terminal excesses recovered;",tests,"bounded literal excess controls matched")
if __name__=='__main__':main()
