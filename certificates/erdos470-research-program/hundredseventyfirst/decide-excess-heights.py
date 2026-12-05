"""Exact state cycle for true excess at every height of one fixed H,q."""
from math import isqrt
from sys import argv

def cycle(H,q):
    ds=sorted({u for j in range(1,isqrt(H)+1) if H%j==0 for u in (j,H//j)})
    assert H%q and q>=2 and all(q%j for j in range(2,isqrt(q)+1))
    M=sum(ds);C=M//(q-1);P=1
    for d in ds[:-1]:P|=P<<d
    Y=P|(P<<H);state=(frozenset({0}),0,False)
    seen={};output=[]
    while state not in seen:
        seen[state]=len(output)
        mask,z,nonzero=state
        v=M-2*H+z
        abundant=v>0 or (v==0 and nonzero)
        semiperfect=abundant and any(v>=i and (P>>(v-i))&1 for i in mask)
        output.append('semi' if semiperfect else 'weird' if abundant else 'not abundant')
        next_z,m=divmod(M+z,q)
        nxt=frozenset(j for j in range(C+1) if any(
            m+j*q>=i and (Y>>(m+j*q-i))&1 for i in mask))
        state=nxt,next_z,nonzero or bool(m)
    t=seen[state]
    return output[:t],output[t:]

def test():
    checked=0
    for H,q in [(14,5),(10,7),(1,3),(315,7),(105,11),(945,11),(906465,786803),(9,5)]:
        if H%q==0:continue
        ini,period=cycle(H,q)
        if H<1000:
            for k in range(4):
                n=H*q**k;ds=[d for d in range(1,n) if n%d==0]
                e=sum(ds)-n
                if e<=0:truth='not abundant'
                else:
                    bits=1
                    for d in ds:
                        if d<=e:bits=(bits | bits<<d)&((1<<(e+1))-1)
                    truth='semi' if (bits>>e)&1 else 'weird'
                assert truth==(ini[k] if k<len(ini) else period[(k-len(ini))%len(period)])
                checked+=1
        print('H,q',H,q,'prefix',ini,'period',period)
    assert cycle(14,5)==(['not abundant','weird'],['semi'])
    print('direct height checks:',checked)

if __name__=='__main__':
    if len(argv)==3:print(cycle(int(argv[1]),int(argv[2])))
    else:test()
