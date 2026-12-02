"""Independent Presburger coverage audit using libisl exact integer sets."""
from ctypes import CDLL,c_void_p,c_char_p,c_int
from ctypes.util import find_library
from itertools import product
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from audit import M,S,X0,X1,Y0,Y1,ALL_HOLES

lib=CDLL(find_library('isl')); ptr=c_void_p

def bind(name,restype,*args):
    f=getattr(lib,name);f.restype=restype;f.argtypes=args;return f
ctx=bind('isl_ctx_alloc',ptr)()
read=bind('isl_set_read_from_str',ptr,ptr,c_char_p)
copy=bind('isl_set_copy',ptr,ptr)
meet=bind('isl_set_intersect',ptr,ptr,ptr)
remove=bind('isl_set_subtract',ptr,ptr,ptr)
free=bind('isl_set_free',ptr,ptr)
empty=bind('isl_set_is_empty',c_int,ptr)
coalesce=bind('isl_set_coalesce',ptr,ptr)

def domain(formula):
    obj=read(ctx,('{ [x,y] : '+formula+' }').encode());assert obj,formula;return obj

def cleared(obj):
    assert obj
    result=empty(obj);assert result in (0,1);return result==1

def row(a,b,c):return f'({a}*x+{b}*y+{c})'

def evaluate(A,B,H,mode,classification):
    e=row(A,B,H)
    core=[f'{X0}<=x<={X1}',f'{Y0}<=y<={Y1}','x+2<=y','x mod 2 = 1','y mod 2 = 1','x mod 3 != 0','y mod 3 != 0',f'1631269518<={e}',f'{e}<3*(x+y)',f'({e} mod 36=6 or {e} mod 36=30)']
    if mode=='three':core.append(f'3*x<={e}')
    if classification:
        core.append('not ('+' or '.join(classification)+')')
    active=domain(' and '.join(core))
    digits=(0,1,3,4,5,6,7,8,9,10,11)
    shifts=sorted(product(digits,repeat=2),key=lambda ij:(abs(ij[0]-A)+abs(ij[1]-B),sum(ij),ij))
    for u,v in shifts:
        if cleared(active):break
        z=row(A-u,B-v,H)
        if u==A and v==B:continue
        # Every such full-core translate consists of actual subset sums from the
        # disjoint lists D(M),xP,yP. A degree bound on n is unnecessary here.
        represented=domain(' and '.join([f'0<={z}<={S}']+[f'{z}!={h}' for h in ALL_HOLES]))
        active=coalesce(remove(active,represented))
    passed=cleared(active)
    if not passed:
        print('remaining affine cases',A,B,H,flush=True)
    free(active);return passed

def run(mode,patterns):
    # These four starting translates and b*x (3<=b<=24) have union of parent
    # spans covering every E below the already-audited margin 10y+3x.
    pattern_count=0;remaining=0
    for A,B in [(0,0),(1,0),(0,1),(1,1)]+[(j,0) for j in range(3,25)]:
        for H in ALL_HOLES:
            e=row(A,B,H)
            classes=[f'(y-x={d} and {e}=x+{M+j})' for d,j in patterns]
            if patterns:classes += [f'{e}=x+y+{M+k}' for k in (-5,-3,-1)]
            if not evaluate(A,B,H,mode,classes):remaining+=1
            pattern_count+=1
    print('mode',mode,'offsets',pattern_count,'survivors outside classification',remaining,flush=True)
    assert remaining==0

if __name__=='__main__':
    import sys
    mode=sys.argv[1]
    patterns=[tuple(map(int,s.split(','))) for s in sys.argv[2:]]
    run(mode,patterns)
