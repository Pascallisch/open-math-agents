"""Check the local A-18 residues against the full positive-unit replay."""
from ast import literal_eval
from hashlib import sha256
from math import lcm
from pathlib import Path
import sys

sys.set_int_max_str_digits(0)


def read_gmp(stream):
    length=int.from_bytes(stream.read(4),'big',signed=True)
    assert length>0
    data=stream.read(length)
    assert len(data)==length
    return int.from_bytes(data,'big')


def main():
    moduli={27}
    for line in Path('quartic48-seed-A18-square-cards.gp').read_text().splitlines():
        p,kind,*extras=literal_eval(line)
        if kind==4:
            q,e=extras
            moduli.add(q**e)
        elif kind in (5,6):
            moduli.update((p**2,p*p+p+1))
    modulus=lcm(*moduli)
    seed,terms,x,y=map(int,Path('quartic48-seed-A18-square-full-unit.tsv').read_text().split())
    assert (seed,terms)==(21339984,36606346)
    path=Path(sys.argv[1])
    assert sha256(path.read_bytes()).hexdigest()=='e79c051fab4bc02bde69c292b7fbb3503a5de0f890e7dc56519d32d024e1c9e5'
    with path.open('rb') as f:
        a,b=read_gmp(f),read_gmp(f)
        assert not f.read(1)
    assert (a%modulus,b%modulus)==(x%modulus,y%modulus)
    assert (x*x-(seed*seed-5)*y*y)%modulus==1
    print('full unit bits',a.bit_length(),b.bit_length(),'local moduli',len(moduli),'combined bits',modulus.bit_length())


if __name__=='__main__':
    main()
