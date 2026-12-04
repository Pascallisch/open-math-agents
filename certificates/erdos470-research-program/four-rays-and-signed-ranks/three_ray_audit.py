"""Independent subset-sum and modular checks for the three-ray rescue."""

def run():
    for j in range(1,9):
        M=3**j
        cantor=[0]
        for i in range(j):
            power=3**i
            cantor += [n+power for n in cantor]
        # A low word fails to reach the permanent component exactly when its
        # residue occurs once among the two-ray subset sums, counting choices.
        residues=[1]+[0]*(M-1)
        for i in range(j):
            for coin in (3**i,5*3**i):
                offset=coin%M
                residues=[v+residues[(k-offset)%M] for k,v in enumerate(residues)]
        unsafe={u for u,k in enumerate(residues) if k==1}
        assert unsafe=={((M-1)//2+4*x)%M for x in cantor}
        cases=0
        # Translation, if possible, is unique; first moments specify it.
        for b in range(M):
            if b%3==0:continue
            E=(-(b+6)*pow(4,-1,M))%M
            equal={(E-b*x)%M for x in cantor}==unsafe
            assert equal==((b*b-16)%M==0)
            cases+=1
        print('j',j,'modulus',M,'singleton residues',len(unsafe),'third coefficients checked',cases)
    # Independently construct actual integer divisor sums, including the
    # exact upper powers of three. Each bit counts one attainable target.
    for b in (7,11,13,17,19,23,25,29,31,35,37,41):
        M=3
        while (b*b-16)%M==0:M*=3
        lower=b*((M-1)//2)
        t=1
        while 3**t<lower:t+=1
        for level in range(t,t+2):
            cap=3**level
            sums=1;mask=(1<<(cap+1))-1
            for i in range(level):
                for r in (1,5,b):
                    sums|=(sums<<(r*3**i))&mask
            width=cap-lower+1
            assert (sums>>lower)&((1<<width)-1)==(1<<width)-1
        print('coefficient',b,'modulus',M,'all targets from',lower,'directly checked to',3**(t+1))
if __name__=='__main__':run()
