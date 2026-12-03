"""Replay all shorter supports and each fixed sixth prime up to 4863."""
from collections import Counter
from math import prod
from pathlib import Path
from runpy import run_path

here=Path(__file__).resolve().parent
support=run_path(str(here/'support.py'))
prime=support['prime']
last_cap=support['last_cap']
ceiling=support['deficient_ceiling']
five_prefixes=support['five_prefixes']
high=run_path(str(here/'high_prime.py'))
group=run_path(str(here.parents[1]/'erdos470-coprime-to-six/grouped_eight.py'))['check_range']


def main():
    # Without 3 the seven largest allowable upper-index factors already give a product below two.
    no_three=(11,13,17,19,23,29,31)
    assert prod(no_three)<2*prod(p-1 for p in no_three)
    four=(3,11,13,17)
    other_five=(3,11,13,17,23)
    assert prod(four)<2*prod(p-1 for p in four)
    assert prod(other_five)<2*prod(p-1 for p in other_five)
    high['lattice'](high['load_cores'](),[],False)
    fives=five_prefixes()
    pinned={tuple(map(int,line.split()[1:-1])):int(line.split()[-1]) for line in (here/'prefixes.tsv').read_text().splitlines()}
    assert fives==pinned and len(fives)==23 and max(fives.values())==10069845
    assert max(v for p,v in fives.items() if p!=(3,11,13,17,19))==276
    six_totals=Counter()
    seven_totals=Counter()
    low_six=0
    maximum=0
    for prefix,upper in sorted(fives.items()):
        cap=last_cap(ceiling(prefix),1)
        start=prefix[-1]+2
        if cap>=start:
            six_totals.update(group(prefix,start,cap))
    # Each nondeficient six-prime prefix is now independently certified as semiperfect.
    for prefix,upper in sorted(fives.items()):
        start=prefix[-1]+2
        for p in range(start,min(upper,4863)+1,2):
            if not prime(p):continue
            low_six+=1
            full=prefix+(p,)
            cap=last_cap(ceiling(full),1)
            maximum=max(maximum,cap)
            if cap>=p+2:
                seven_totals.update(group(full,p+2,cap))
    assert (low_six,maximum)==(839,49130319994)
    assert (six_totals['boxes'],six_totals['ranges'],six_totals['individual'])==(17415,3203,0)
    assert (seven_totals['boxes'],seven_totals['ranges'],seven_totals['individual'])==(16800277,3112688,0)
    print('five-prime prefixes',len(fives),'six-prime replay',dict(six_totals))
    print('fixed six-prime prefixes',low_six,'largest upper bound on the final prime',maximum)
    print('seven-prime replay',dict(seven_totals))


if __name__=='__main__':
    if not __debug__:raise SystemExit('Use Python with assertions enabled.')
    main()
