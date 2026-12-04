"""Restriction on any two non-Mersenne primes with arbitrarily many repeated Mersennes."""
from orthants import Certificates, F, cap, small, ratio, prod, Path
import sys

def main(folder):
    certs=Certificates()
    for p in (5,11):
        certs.load(folder/f'single-ordinary-{p}.json')
    M=prod(ratio(t,-1) for t in small(60))*F(2**60,2**60-2)
    assert M*ratio(23,-1)*ratio(29,-1)<2
    for p in (5,11,13,17,19):
        upper=certs.envelope((p,),60,all_m=True)
        print('smaller ordinary prime',p,'largest allowed other ordinary prime at most',cap(upper))
    # With the 945 certificate removed, upper envelope must permit abundance.
    d=Certificates()
    source=folder/'single-ordinary-5.json'
    import json
    obj=json.loads(source.read_text())
    assert any(int(row['n'])==945 for row in obj['certificates'])
    for row in obj['certificates']:
        if int(row['n'])==945:
            continue
        d.add([(p,e) for p,e in zip(obj['primes'],row['exponents']) if e],row['n'],row['excess'],row['summands'])
    assert d.envelope((5,),60,all_m=True)>2
    print('missing 945 opens an abundant exponent box')

if __name__=='__main__':
    main(Path(sys.argv[1]))
