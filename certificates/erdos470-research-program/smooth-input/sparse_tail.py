"""Check margins for arbitrarily many exterior primes of bounded reciprocal weight."""
from fractions import Fraction as F
from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path

folder=Path(__file__).resolve().parent
source=folder/'smooth-one-exterior.py'
if not source.exists():source=folder.parent/'literature'/source.name
spec=spec_from_file_location('intervals',source)
m=module_from_spec(spec)
spec.loader.exec_module(m)
boxes=[];exceptions=[]
def visit(box,depth=0):
    upper,e,free=box
    if upper<=F(70,37):return
    interval=m.uniform_interval(e,free)
    if interval is None:
        if not free or depth>=12:
            exceptions.append((m.value(e),2*m.value(e)-m.sigma_core(e),free));return
        for child in m.children(*box):visit(child,depth+1)
        return
    C,_=interval
    _,bits=m.proper_interval(e)
    fringe=[i for i in range(C+1) if bits>>i&1]
    assert fringe and fringe[0]==0 and fringe[-1]==C
    delta=max([1]+[j-i for i,j in zip(fringe,fringe[1:])])
    h=m.value(e);w=m.sigma_core(e)-h-2*C+1
    assert w>0
    boxes.append((C,F(4*h*delta,w)))
for row in m.deficient_boxes():visit(row)
print('covered boxes',len(boxes),'maximum fringe',max(c for c,_ in boxes),'strict deficiency bound',max(x for _,x in boxes))
print('uncovered lower corners (h,deficiency,free axes)',exceptions)
