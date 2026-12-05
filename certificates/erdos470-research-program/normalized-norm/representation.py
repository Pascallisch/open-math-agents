"""Construct and independently verify proper-divisor sums for the two abundant endpoints."""
import argparse
import json
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory


def add_coin(values,coin,limit):
    for total,used in list(values.items()):
        if total+coin<=limit:values.setdefault(total+coin,used+[coin])


def representation(powers,target):
    small={0:[]}
    for coin in [1,3,5,9,15]:add_coin(small,coin,22)
    a,b=powers[0][1],powers[1][1]
    coins=sorted(3**i*5**j for i in range(a+1) for j in range(b+1))[:-1]
    partial=[0];early={0:[]};cut=None
    for i,c in enumerate(coins):
        partial.append(partial[-1]+c)
        if cut is not None:
            assert c<=partial[-2]-45
            continue
        add_coin(early,c,partial[-1])
        if partial[-1]>60 and all(z in early for z in range(23,partial[-1]-22)) and coins[i+1]<=partial[-1]-45:
            cut=i+1
    assert cut is not None

    def base(i,x):
        assert 0<=x<=partial[i]
        if x<=22:return small[x]
        if x>=partial[i]-22:return sorted(set(coins[:i])-set(small[partial[i]-x]))
        if i==cut:return early[x]
        if x<=partial[i-1]-23:return base(i-1,x)
        return [coins[i-1]]+base(i-1,x-coins[i-1])

    def descend(f,x):
        if x<=22:return small[x]
        if not f:return base(len(coins),x)
        p,e=f[-1];prefix=f[:-1]
        if x<p+23:return descend(prefix,x)
        y=(x-23)//p
        if y<23 and y not in small:y-=1
        z=x-p*y
        remaining=prefix+([(p,e-1)] if e>1 else [])
        return descend(prefix,z)+[p*d for d in descend(remaining,y)]
    return descend(powers[2:],target)


def ordinal(d,powers):
    index=0;mult=1
    for p,a in powers:
        e=0
        while d%p==0:d//=p;e+=1
        assert e<=a
        index+=mult*e;mult*=a+1
    assert d==1
    return index


def main():
    k=argparse.ArgumentParser();k.add_argument('--gp',default='gp');opts=k.parse_args();root=Path(__file__).parent
    old=json.loads((root/'coprime-three-five-signed-near.json').read_text())['cards']
    corrected=json.loads((root/'coprime-three-five-twelfth.json').read_text())['cards']
    bracket=json.loads((root/'coprime-three-five-twelfth-bracket.json').read_text())['cases']
    cards=[];checks=[]
    for c,o in zip(corrected,old):
        E=c['E']
        w=next(r for r in bracket if r['stage']==3 and r['E']==E and r['direction']=='abundant')
        powers=sorted([tuple(z) for z in o['seed']+o['planted']]+[(c['q'],2)]+[(p,12) for p in w['extras']])
        n=w['integer'];target=w['true_excess'];ds=representation(powers,target)
        assert len(set(ds))==len(ds) and all(0<d<n and n%d==0 for d in ds) and sum(ds)==target
        ids=sorted(ordinal(d,powers) for d in ds);offsets=[ids[0]]+[y-x for x,y in zip(ids,ids[1:])]
        checks.append([powers,n,target,offsets])
        cards.append(dict(target=E,bases=powers,proper_divisor_count=len(ids),ordinal_differences=offsets))
    code=r'''
check(c)={
 my(f=c[1],n=c[2],E=c[3],v=c[4],id=0,z,d,acc=0,radix);
 if(prod(i=1,#f,f[i][1]^f[i][2])!=n,error("input"));
 if(prod(i=1,#f,sum(j=0,f[i][2],f[i][1]^j))-2*n!=E,error("excess"));
 for(i=1,#v,if(i>1&&v[i]<=0,error("duplicate"));id+=v[i];z=id;d=1;
   for(j=1,#f,radix=f[j][2]+1;d*=f[j][1]^(z%radix);z=z\radix);
   if(z||n%d||d>=n,error("divisor"));acc+=d);
 if(acc!=E,error("wrong sum"));1
};
for(i=1,#CC,check(CC[i]));
'''
    with TemporaryDirectory() as td:
        f=Path(td)/'replay.gp';f.write_text('CC='+json.dumps(checks)+';\n'+code)
        gp=run([opts.gp,'-fq',str(f)],check=True,capture_output=True,text=True)
        assert '***' not in gp.stderr,gp.stderr
    print(json.dumps(cards,separators=(',',':')))

if __name__=='__main__':main()
