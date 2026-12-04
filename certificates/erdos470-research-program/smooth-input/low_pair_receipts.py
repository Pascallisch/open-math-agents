"""Validate cell coverage, target masks, integer caps and the different enumeration order."""
from pathlib import Path
import sys

def load_cells(file):
    out={}
    for line in file.read_text().splitlines():
        i,h,s,u,v,f,*axes=map(int,line.split())
        assert i not in out and u<2*v
        out[i]=((4*v-1)//(2*v-u),axes[-1])
    assert set(out)==set(range(512))
    return out
def check(file, cells, required):
    found=set();pairs=visits=0
    for line in file.read_text().splitlines():
        v=line.split()
        assert len(v)==9 and v[4]=='total' and v[7]=='hits' and v[8]=='0'
        i,cap,p,n=map(int,v[:4]); assert i not in found and cap==cells[i][0]
        pairs+=p;visits+=n;found.add(i);assert (pairs,visits)==tuple(map(int,v[5:7]))
    for E in required:
        need={i for i,(_,mask) in cells.items() if mask & (1<<E)}
        assert need<=found,(E,need-found)
    return len(found),pairs,visits
if __name__=='__main__':
    folder=Path(sys.argv[1]);cells=load_cells(folder/'scout-512-boxes.txt')
    first=[3,4,9,11,16,17,20,21,22,23,24,25,26,27,28,29,30,34,35,38,45]
    print('first',check(folder/'smooth-two-fringe-first.txt',cells,first))
    print('additional 8 and 14',check(folder/'smooth-two-fringe-light.txt',cells,[8,14]))
