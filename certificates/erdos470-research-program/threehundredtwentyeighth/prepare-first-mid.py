"""Build complete first-lane narrow affine discriminant records."""
from hashlib import sha256
from pathlib import Path
import json,sys
floor,limit=map(int,sys.argv[1:3])
assert 0<=floor<limit<=10**6
excluded={(r['p'],r['q'],r['r']) for r in json.loads(Path('early-crt-top-factor-3e32.json').read_text()) if r['status']=='exact' and not r['candidates']}
x,w=169,2196
total=selected=slots=0
H=sha256()
dest=Path(f'first-mid-{floor+1}-{limit}.tsv')
with dest.open('x') as f,Path('early-crt-surviving-3e32.ndjson').open() as data:
    for line in data:
        if not line.startswith('{"lane":"first"'):continue
        total+=1
        a=json.loads(line)
        key=tuple(a[k] for k in ('p','q','r'))
        n=int(a['fine'])
        if key in excluded or n<=floor or n>limit:continue
        start,step,m,C,lo,hi=map(int,(a['start'],a['step'],a['m'],a['C'],a['lo'],a['hi']))
        assert (w*start+39)%m==w*step%m==(x*start+3)%C==x*step%C==0
        R=(w*start+39)//m
        Rstep=w*step//m
        L=(x*start+3)//C-R-1
        Lstep=x*step//C-Rstep
        assert min(R,Rstep,L,Lstep)>0 and 97<lo<=hi
        assert L+Lstep*(n-1)<2**64 and 4*(R+Rstep*(n-1))<2**128
        # Individual affine differences must also fit the native parser, even at n=1.
        assert max(Lstep,Rstep)<2**128
        row='\t'.join(map(str,(*key,n,lo,hi,L,Lstep,R,Rstep)))+'\n'
        f.write(row)
        H.update(row.encode())
        selected+=1
        slots+=n
assert total==1161174
print('range',floor+1,limit,'states',selected,'slots',slots,'sha256',H.hexdigest())
