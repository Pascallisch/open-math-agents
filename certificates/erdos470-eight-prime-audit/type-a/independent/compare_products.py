"""Compare two fixed-width little-endian product inventories as exact multisets."""
from hashlib import sha256
from pathlib import Path
import sys

def canonical(path):
    s=Path(path).read_bytes()
    assert len(s)%16==0
    rows=sorted(s[i:i+16] for i in range(0,len(s),16))
    return b''.join(rows)

if __name__=='__main__':
    left,right=map(canonical,sys.argv[1:]); assert left==right
    print('identical products with multiplicity',len(left)//16,'sha256 of lexicographically sorted 16-byte records',sha256(left).hexdigest())
