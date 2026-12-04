"""A residue class whose entire ternary cylinder is represented using the first pair."""
from collections import deque
from pathlib import Path
import runpy

machine=runpy.run_path(str(Path(__file__).with_name('variable_coefficients.py')))['machine']

def cylinder(a):
    masks,edges,unsafe=machine(a)
    queue=deque([(0,0,0)])
    visited={0}
    while queue:
        state,j,r=queue.popleft()
        if state not in unsafe:
            assert masks[state]&1 and all(nxt not in unsafe for nxt in edges[state])
            if r==0:
                r+=3**j
                j+=1
            return j,r
        for digit,nxt in enumerate(edges[state]):
            if nxt not in visited:
                visited.add(nxt)
                queue.append((nxt,j+1,r+digit*3**j))
    raise AssertionError('no accepting cylinder found')

if __name__=='__main__':
    for a in (5,7,11,13,19,25,31,43,67):
        j,r=cylinder(a)
        print('a',a,'digits',j,'residue',r,'modulus',3**j,'coefficient factor',(3**j-1)//2)
