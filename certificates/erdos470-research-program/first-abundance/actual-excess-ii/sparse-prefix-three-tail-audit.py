H=7342932460058674499064847886545578558309897230761555231105065
sigma=14685864920117348851400778377823407739133798515858330806648832
s=sigma-H;g=954;U=100088415978312721
low=[d for d in range(1,g) if H%d==0]
running=0; gaps=[]
for d in low:gaps.append(d-running);running+=d
assert running==1892 and low[-1]==951 and running-low[-1]==941 and max(gaps)==10
possible={0}
for d in low:possible|={x+d for x in possible}
vals=sorted(possible)
assert vals[0]==0 and vals[-1]==1892 and max(b-a for a,b in zip(vals,vals[1:]))==10
B=(s-2*g+1)//10
assert B==734293246005867435233593049127782918082390128509677557554186
assert 6*U*U<B
print('low-coin sum',running,'max subset gap',10,'B10',B,'6U²',6*U*U)
