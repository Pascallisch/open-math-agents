"""Verify the exact polynomial family, actual factors and signed divisor sums."""
import json
from math import gcd, prod
from sympy import factor_list, symbols


V0 = 11011
V = 3003**2
G = 819
A = (V0 - 3)//2
S = V-G
a = 5581
first = 87377714703109948283167
step = 641564698349167146784230
index = 177356
factor_list_z = [84888527, 1873505441, 715455656521, 318086502364730633,
                 307338763447522918892271676329767041124851763026795238081]


def values(n):
    u = a*a*(4*V0*n*n-1)
    z = n*(3-A*u-4*V0*n*n)
    h_half = (A*a*a+1)*(V0*n*n*(A*a*a+1)-1)
    return u,z,h_half


def main():
    n_symbol=symbols('n')
    us,zs,hn=values(n_symbol)
    hs=hn/a**4
    ms=2*hs*us+4-V0
    ps=2*V0*zs**2+us
    qs=us*ms*(ms-1)+3*ms-2-2*hs
    assert (V0*zs**2-hs*us**2+A*us-1).expand()==0
    assert (ps-us*ms-2).expand()==0
    degrees=[[(int(poly.as_poly().degree()),e) for poly,e in factor_list(f)[1]] for f in (ps,qs)]
    assert degrees==[[(6,1)],[(10,1)]]
    n=first+index*step
    u,z,hn=values(n)
    z=abs(z)
    H,rem=divmod(hn,a**4)
    assert rem==0 and H%8==2 and H%3!=2
    assert prod(factor_list_z)==z and min(factor_list_z)>V and len(set(factor_list_z))==len(factor_list_z)
    assert gcd(z,V)==1 and (z*z-1)%22021==0
    w=V0*z*z
    m=2*H*u+4-V0
    p=u*m+2
    q=u*m*(m-1)+3*m-2-2*H
    r=2*H+V0-2
    j=u+1-r
    D=u*(p+1)+1
    coeff=2*H*u+2
    assert u*u<p==2*w+u and 1<=r<=u and 1<=j<=u
    assert w==H*u*u-A*u+1
    assert coeff==(2*w-1)*p-u*q and D*coeff==p*p+(u*V0-2*u-1)*p+u*r
    assert D*q==(p-u-1)*(p*p+p+1)-p*V0+j
    assert q>p*V
    assert (2*w-1)*(p*p+p+1)*(q+1)-2*w*p*p*q==p*V0-j
    sigma_B=prod(t*t+t+1 for t in factor_list_z)
    stationary_difference=z*z-22021*(sigma_B-z*z)-1
    assert stationary_difference>0 and stationary_difference%22021==0
    full_sigma=(V+S)*sigma_B*(p*p+p+1)*(q+1)
    true_excess=full_sigma-2*V*z*z*p*p*q
    proxy_excess=p*V-G*j
    assert true_excess==proxy_excess-G*stationary_difference*(p*p+p+1)*(q+1)<0
    negatives=[]
    for i,forbidden in ((198,1723),(58424,29167)):
        old_n=first+i*step
        _,old_z,_=values(old_n)
        assert old_z%forbidden==0 and forbidden<V
        negatives.append([i,forbidden])
    print(json.dumps(dict(a=a,first=first,step=step,index=index,n=n,u=u,z=z,H=H,r=r,j=j,
                          p=p,q=q,terminal_digits=[len(str(p)),len(str(q))],
                          Q_irreducible_degrees=degrees,z_primes=factor_list_z,
                          stationary_discrepancy=stationary_difference,sigma_B=sigma_B,
                          true_sigma=full_sigma,true_excess=true_excess,
                          formal_stationary_excess=proxy_excess,early_failed_gaps=negatives),
                     separators=(',',':')))


if __name__=='__main__':
    main()
