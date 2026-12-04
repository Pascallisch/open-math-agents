"""Independent finite-field replay of the three shift-support character tests."""
from itertools import product
from math import prod
import json
def run(qs,ps):
    rows={p:[pow(q,(p-1)//5,p) for q in qs] for p in ps}
    solutions=[]
    ranks=[]
    for j in range(len(ps)+1):
        keep=[]
        for v in product(range(5),repeat=len(qs)):
            if all(prod(pow(t,e,p) for t,e in zip(rows[p],v))%p==1 for p in ps[:j]):
                keep.append(v)
        ranks.append(len(keep))
        if j==len(ps):solutions=keep
    assert solutions==[(0,0,0,0)]
    return dict(qs=qs,ps=ps,quintic_rows=rows,partial_survivors=ranks,solutions=solutions)
if __name__=='__main__':
    print(json.dumps([run([2,3,7,19],[11,31,41,71]),run([2,3,13,19],[11,31,71,151]),run([2,3,13,19],[11,31,71,191])]))
