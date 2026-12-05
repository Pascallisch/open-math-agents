"""Independent arithmetic audit of Thing 2's listed concrete valuation consequences."""
from pathlib import Path
from math import prod,isqrt
import ast,re
import sys
base=Path(__file__).resolve().parent.parent
if len(sys.argv)>1:
    source=Path(sys.argv[1])
else:
    source=next(p for p in (base/'two-exterior-all-heights/all-supports.txt',base/'ninetyninth/all-supports.txt') if p.is_file())
text=source.read_text()
def v(n,p):
    k=0
    while n%p==0:n//=p;k+=1
    return k
def rows(E):
    sec=text.split('Excess '+str(E)+':')[1].split('Excess')[0].splitlines()[1:]
    return [list(map(ast.literal_eval,re.findall(r'\[.*?\]',l))) for l in sec if l.strip()]
def check(E,nums,atleast):
    ell=5 if E==10 else 3
    ss=set()
    for i in nums:
        fixed,tail=rows(E)[i-1];ss.add(tuple(sorted(r for r,x in fixed+tail if x>1)))
        C=prod((r*x-1)//(r-1) for r,x in fixed)
        n=prod(x for r,x in fixed+tail)
        assert v(n,ell)>v(E,ell) and v(C,ell)>=atleast,(E,i)
    return len(ss)
assert check(6,[3,4,*range(12,18),19],1)==5
assert check(6,[18],0)==1
assert check(18,[3,4,6,8,9,11,12],1)
assert check(18,[5,7,10],2)
assert check(10,[1,2,14],1)==3
F,T=rows(10)[6];ell=5
C=prod((r*x-1)//(r-1) for r,x in F)
y0=prod(x for r,x in F)
assert v(C,ell)>=3 and v(y0,ell)==1
assert set(r for r,x in T)=={13,19,29} and y0%7==0
assert pow(y0//5,2,5)==4 and pow(19,2,5)==pow(29,2,5)==1
prime=524309
assert all(prime%r for r in range(2,isqrt(prime)+1))
assert prime%3==2 and prime%5==4
print('Verified all listed row valuation bounds, counts of affected supports, the modulo-25 row and the discriminating prime.')
