from sympy import factorint
V=[(3,2),(5,1),(7,1),(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1)]
x=88494327859513
primesP=set(p for p,_ in V)|{x}
for p,e in V:
    s=(p**(e+1)-1)//(p-1); f=factorint(s)
    bad=[l for l in f if l in primesP]
    print(f"sigma({p}^{e})={s}={f}  shared-with-P:{bad}")
for b in range(1,4):
    s=(x**(b+1)-1)//(x-1); f=factorint(s,limit=10**6)
    print(f"sigma(x^{b}) small factors {dict((k,v) for k,v in f.items() if k<10**6)}  shared:{[l for l in f if l in primesP]}")
print('x mod 3,5,7:',x%3,x%5,x%7)
