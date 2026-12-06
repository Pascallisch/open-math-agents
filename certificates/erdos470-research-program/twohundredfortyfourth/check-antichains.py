"""Independent enumeration by increasing distinct odd parts and literal lcm sorting."""
from pathlib import Path
from math import lcm

here = Path(__file__).resolve().parent
rows = [set() for _ in range(161)]
partitions = 0
def visit(next_part, total, value):
    global partitions
    for d in range(next_part, 161-total, 2):
        t, v = total+d, lcm(value, d)
        rows[t].add(v)
        partitions += 1
        visit(d+2, t, v)
visit(1, 0, 1)
independent = {}
for e in range(1, 161):
    keep = []
    for v in sorted(rows[e]):
        if not any(v % k == 0 for k in keep):
            keep.append(v)
    independent[e] = keep
checked = set()
for row in (here/'incoming/duet/excess160.out').read_text().splitlines():
    if row.startswith('time '):
        continue
    a, b, *tail = row.split()
    e, count = int(a), int(b)
    assert e not in checked and count == len(independent[e])
    vals = [int(v) for v in tail if v != '...']
    if tail and tail[-1] == '...':
        assert vals == independent[e][:len(vals)]
    else:
        assert vals == independent[e]
    checked.add(e)
assert checked == set(independent)
(here/'antichains-complete.txt').write_text(''.join(' '.join(map(str,[e,len(vals),*vals]))+'\n' for e,vals in independent.items()))
print(f'All 160 counts and all printed values agree, {partitions} independent increasing odd-part partitions')
print('Total antichain entries:',sum(map(len, independent.values())))
for e in (2, 6, 8, 10, 18, 160):
    row = independent[e]
    print(e, len(row), row if e < 160 else '')
