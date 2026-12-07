"""Director's independent count/endpoint audit of the signed T22 trap receipt and T24 ceiling."""
import argparse
import base64
from fractions import Fraction
from hashlib import sha1
from pathlib import Path
from runpy import run_path

here=Path(__file__).resolve().parent
oid='1e9db0c6f4bdade8ba58e27c3f89eec6455c833f'
s4=Fraction(3**7-1,(3-1)*3**6)*Fraction(5**7-1,(5-1)*5**6)*Fraction(17,16)*Fraction(229,228)
assert s4==Fraction(83105362019,41553000000)
gap=2-s4
print('S4 reconstructed from stated extremizer; maximality requires separate replay.')
print('ceilings',int(2/gap+Fraction(1,3)),int(4/gap+Fraction(1,3)))
assert int(2/gap+Fraction(1,3))==130264 and int(4/gap+Fraction(1,3))==260528
assert 492046-9494-305149==177403
assert 1315511-1145795-97819==71897
parser=argparse.ArgumentParser()
parser.add_argument('receipt',type=Path)
args=parser.parse_args()
raw=args.receipt.read_bytes()
assert sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==oid
rows=[]
for line in raw.decode().splitlines():
    arm,seed,*v=line.split()
    assert (arm,seed)==('DIRECT-INT','trap')
    rows.append(tuple(map(int,v)))
assert len(rows)==55
assert rows[0][0]==0 and rows[-1][1]==541700044234
assert all(a[0]<=a[1] for a in rows) and all(b[0]==a[1]+1 for a,b in zip(rows,rows[1:]))
totals=tuple(sum(a[k] for a in rows) for k in (4,5,6))
assert totals==(21874211788,21074,0)
print('contiguous receipts',len(rows),'direct range',rows[0][0],rows[-1][1],'slots/exact/hits',*totals)
print('Full independent visit of all slots and an independent S4 supremum search remain outstanding.')
