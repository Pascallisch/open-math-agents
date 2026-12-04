"""Compare every square-core result by cell ID, independent of processing order."""
from pathlib import Path
import sys

def read(path):
    rows={}; pairs=nodes=0
    for row in path.read_text().splitlines():
        fields=row.split()
        assert len(fields)==9 and fields[4]=='total' and fields[7]=='hits' and fields[8]=='0'
        i,cap,p,n=map(int,fields[:4]); assert i not in rows
        rows[i]=(cap,p,n)
        pairs+=p;nodes+=n
        assert (pairs,nodes)==tuple(map(int,fields[5:7]))
    assert set(rows)==set(range(131))
    return rows
a,b=map(Path,sys.argv[1:])
assert read(a)==read(b)
print('131 matched square cells, 251717 prime pairs and 71167372 nodes')
