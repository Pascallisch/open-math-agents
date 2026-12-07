"""Pratt certificates (checkable, recursive N-1 proofs) for every small prime used in AE-P16/P18/P17,
and an independent verifier that uses only integer arithmetic (no probabilistic test)."""
import json, cypari2
pari=cypari2.Pari()
def factor(n):
    f=pari.factor(n); return [(int(f[i,0]),int(f[i,1])) for i in range(int(pari.matsize(f)[0]))]
def cert(n):
    if n==2: return {"n":2}
    fs=factor(n-1)
    for a in range(2,n):
        if pow(a,n-1,n)==1 and all(pow(a,(n-1)//q,n)!=1 for q,_ in fs): break
    else: raise ValueError(n)
    return {"n":n,"a":a,"factors":[[q,e,cert(q)] for q,e in fs]}
def verify(c):
    n=c["n"]
    if n==2: return True
    a=c["a"]; prod=1
    for q,e,sub in c["factors"]:
        if sub["n"]!=q or not verify(sub): return False
        prod*=q**e
        if pow(a,(n-1)//q,n)==1: return False
    return prod==n-1 and pow(a,n-1,n)==1
NUMS={"P16 square K small factors":[37,173,199,587,81943973],
      "P16 singleton K small factors":[1109,1366291,154062182763899],
      "P16/P18 floor t":[345874484812139,345874484812141,345874485812161,345874584811141],
      "P17 primes of sigma(317^4), sigma(631^h)":[11,311,2961121,79,199081]}
out={}
for k,v in NUMS.items():
    for n in v:
        c=cert(n); assert verify(c); out[str(n)]=c
    print(k,"Pratt-certified:",v)
json.dump(out,open('pratt_certificates.json','w'))
# independent re-verification from file
d=json.load(open('pratt_certificates.json')); assert all(verify(c) for c in d.values()); print("re-verified",len(d),"certificates from file")
