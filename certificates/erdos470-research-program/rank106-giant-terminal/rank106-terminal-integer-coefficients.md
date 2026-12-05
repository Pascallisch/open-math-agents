# Integer coefficients at a 106-prime late escape

Conditional on the recovered-prefix hypotheses and the narrow-shell consequence below, this is a constraint, not an exclusion. Let W be deficient with 2W-sigma(W)=210 and W>=140289176831443395. Suppose a strictly primitive abundant N has 105 intermediate distinct complete prime blocks p_i^a_i and one larger terminal prime P>=W², and let M=W product p_i^a_i. Assume W-392<=p_i<=W+40872. These p_i are odd, so c_i=p_i-W are distinct even integers. Let b_j count blocks with exponent exactly j. Taylor expansion gives

log(I(M)/2)=A2/W²+A3/W³+R4,
A2=-5460-sum(c_i)-b1,
A3=-385840+sum(c_i²)-sum(c_i)+2 sum_{a_i=1} c_i-b2.

The elementary estimates on this finite shell give |A3|<2*10^11 and |R4|<10^17/W^4: expand -log(1-1/p_i)+log(1-p_i^(-a_i-1)) through degree three; the aggregate leading fourth-order terms are below 8*10^15/W^4, leaving a generous error margin, and the core contributes log(1-105/W). Each A_i here is an integer.

M is deficient by strict primitivity. If A2>=1 then M is abundant; if A2=0, the argument below with sum(c)=-5460-b1 gives A3>=206955, again contradicting deficiency. If A2<=-2, the maximum terminal log increment -log(1-1/P), P>=W², cannot offset the deficit. Thus A2=-1, so sum(c)+b1=-5459 and b1 is odd.

Distinct even c imply sum(c²) >= 105*(105²-1)/3 + sum(c)²/105. Because sum(c)=-5459-b1, each c>=-392, and b1,b2<=105,
A3 >= 5459²/105+5459-784*105-105 = 21719251/105 > 206850.
Therefore A3>=206851. This conclusion holds for every exponent of the terminal P, not only a singleton.

When the terminal exponent is exactly 1, put D=2M-sigma(M)>0 and rho=sigma(M)/D=1/(exp(-log(I(M)/2))-1). The above remainder bound and 1/(exp(v)-1)>=1/v-1 imply rho>=W²+A3 W-10^17-1>W²+206850W. If additionally 0<E<400W, then E=sigma(M)-DP and D is a positive multiple of 210, giving P=rho-E/D>W²+206848W. This merely moves the terminal prime's possible location; it does not prohibit the required rational approximation. For exponent >=2 the singleton identity for E is invalid, and the full geometric expression must be used.
