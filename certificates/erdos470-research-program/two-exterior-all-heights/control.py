"""Plant four positive output intervals and one impossible index interval."""
from pathlib import Path
from subprocess import run
from sys import argv
from tempfile import TemporaryDirectory

scale=1<<70
p,q=524309,1000003
with TemporaryDirectory() as scratch:
    rows=[]
    for i in (1,2):
        for j in (1,2):
            vp,vq=p-(i==2),q-(j==2)
            up,uq=p+(i==1),q+(j==1)
            cap=2*scale*vp*vq//(up*uq)+1
            rows.append(f'{cap} {i} {j} 0 0 0')
    rows.append(f'{scale} 0 0 0 0 0')
    source=Path(scratch)/'cells'; output=Path(scratch)/'hits'
    source.write_text('\n'.join(rows)+'\n')
    run([argv[1],source,output],check=True)
    hits={tuple(map(int,line.split())) for line in output.read_text().splitlines()}
    for i in (1,2):
        for j in (1,2):
            assert (i,j,0,0,0,p,q,i,j) in hits
    assert all(row[0] for row in hits)
    print('four prespecified pair/category controls recovered; low-index control excluded')
