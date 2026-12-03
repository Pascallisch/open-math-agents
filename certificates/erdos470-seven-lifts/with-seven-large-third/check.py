from collections import Counter
from fractions import Fraction
from math import prod
from pathlib import Path
from runpy import run_path
import json

folder = Path(__file__).resolve().parent
previous = folder.parent / 'without-five-seven'
support = run_path(str(previous / 'support.py'))
group = run_path(str(folder.parents[1] / 'erdos470-coprime-to-six/grouped_eight.py'))['check_range']
prime = support['prime']
next_prime = support['next_prime']
cap = support['last_cap']
deficient_ceiling = support['deficient_ceiling']


def upper(ps):
    return prod(Fraction(p, p-1) for p in ps)


def five_supports(ps):
    if len(ps)==5:
        assert upper(ps) < 2
        bound = cap(upper(ps),2)
        if bound>=ps[-1]+2:
            yield ps,bound
        return
    p=next_prime(ps[-1])
    while upper(ps)*Fraction(p,p-1)**(7-len(ps))>2:
        yield from five_supports(ps+(p,))
        p=next_prime(p)


def run():
    assert upper((3,7,31,37,41,43,47))<2
    assert upper((3,7,23,29,31))<2
    counts_six = Counter()
    counts_seven = Counter()
    seven_supports = []
    fives = {}
    for third in (23,29):
        fives.update(five_supports((3,7,third)))
    for ps,high_p in sorted(fives.items()):
        low=ps[-1]+2
        max_p=cap(upper(ps),1)
        if max_p>=low:
            counts_six.update(group(ps,low,max_p))
        for p in range(low,high_p+1,2):
            if prime(p):
                six=ps+(p,)
                qmax=cap(deficient_ceiling(six),1)
                seven_supports.append((six,qmax))
    for six,qmax in seven_supports:
        if qmax>=six[-1]+2:
            counts_seven.update(group(six,six[-1]+2,qmax))
    result={'five_prefixes':len(fives),'six_prefixes':len(seven_supports),'maximum_q_cap':max(q for p,q in seven_supports),
            'six_check':dict(counts_six),'seven_check':dict(counts_seven),
            'five_rows':[[list(ps),m] for ps,m in sorted(fives.items())],
            'six_rows':[[list(ps),m] for ps,m in seven_supports]}
    assert result==json.loads((folder/'ranges.json').read_text())
    print({k:v for k,v in result.items() if k not in ('five_rows','six_rows')},flush=True)


if __name__=='__main__':
    assert __debug__
    run()
