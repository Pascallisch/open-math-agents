"""Independent replay by sieving the two forms 6j−1 and 6j+1 together."""
from math import isqrt
from pathlib import Path

ROOT=Path(__file__).resolve().parent
X=10**9
DEN=10**15
CENTERS=(72,102,192,282,312,522,822,1032,1152,1452,1872,2082)


def strikes():
    end=isqrt(X+2)
    sieve=bytearray([1])*(end+1)
    for p in range(2,isqrt(end)+1):
        if sieve[p]:
            sieve[p*p::p]=bytes((end-p*p)//p+1)
    for p in range(5,end+1):
        if sieve[p]:
            inv=pow(6,-1,p)
            for offset in (-1,1):
                # Do not remove a form equal to p itself.
                first=(p*p-offset+5)//6
                yield p,(-offset*inv)%p,first


def main():
    cuts=list(strikes());hist={};top=(X+1)//6+1
    B=DEN//3+DEN//5;count=1;eligible=0
    seed_bans={c:(c-1,c+1) for c in CENTERS}
    for start in range(1,top,400000):
        stop=min(top,start+400000)
        flags=bytearray([1])*(stop-start)
        for p,residue,minimum in cuts:
            lower=max(start,minimum)
            first=lower+(residue-lower)%p
            if first<stop:
                flags[first-start::p]=bytes((stop-1-first)//p+1)
        i=flags.find(1)
        while i>=0:
            c=6*(i+start)
            B+=DEN//(c-1)+DEN//(c+1);count+=1
            if c>8 and all(c%p and (c+2)%p for p in (5,7)):
                eligible+=1
                if eligible<=len(CENTERS):
                    assert c==CENTERS[eligible-1]
                else:
                    mask=0
                    for j, (left,right) in enumerate(seed_bans.values()):
                        if 0 in (c%left,(c+2)%left,c%right,(c+2)%right):
                            mask |= 1<<j
                    weight=-((-DEN)//(c-2))-((-DEN)//c)
                    hist[mask]=hist.get(mask,0)+weight
            i=flags.find(1,i+1)
    records=(ROOT/'one-billion.tsv').read_text().splitlines()
    assert list(map(int,records[0].split()))==[X,count,eligible,B,DEN]
    assert hist==dict(tuple(map(int,line.split())) for line in records[1:])
    print('Independent wheel audit',count,eligible,B,'occupied masks',len(hist))


if __name__=='__main__':
    main()
