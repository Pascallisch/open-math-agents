import sympy as s
p,x,j,D=s.symbols('P x j D');L=p/3
for cs in [(2,4,8),(-2,2,4),(-2,2,8),(-2,4,8)]:
 k=3-sum(cs);h=1-2*sum(cs)+sum(c*c for c in cs);m=3*h-k*k
 W=3*(x-p)+9-k;H=s.prod(x+c for c in cs);S=s.prod(x+c+1 for c in cs)
 F=s.expand(18*((L-1)*S*(L*W+p*(p-3)+j)-L*H*((L-1)*W+p*(p-3)+j)-W*(L+(x-p)/6)))
 z=s.solve(F.coeff(p,2),x)[0];T=F.subs(x,z).expand(); U=T.coeff(p); V=T.subs(p,0); u=U.coeff(j)
 F2=s.expand(U*(x-p-z)-V-u*m*(x-z)/9)
 re=s.factor(s.resultant(F,F2,j)); print(cs,'resultant',s.factor(re.subs(x,p+D)))
