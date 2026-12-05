"""Run every split into two prime runs, resuming completed fixed-length ranges."""
import argparse
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from subprocess import run


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('binary', type=Path)
    parser.add_argument('directory', type=Path)
    parser.add_argument('--jobs', type=int, default=1)
    options = parser.parse_args()
    options.directory.mkdir(parents=True, exist_ok=True)
    ranges = [(left, min(815, left + 15)) for left in range(3, 816, 16)]

    def shard(bounds):
        a, b = bounds
        path = options.directory / f'{a:03}-{b:03}.txt'
        if not path.exists():
            result = run([str(options.binary.resolve()), '410', '818', str(a), str(b), '2'],
                         check=True, capture_output=True, text=True).stdout
            temp = path.with_suffix('.partial')
            temp.write_text(result)
            temp.replace(path)
        rows = [line.split() for line in path.read_text().splitlines()]
        assert len(rows) and rows[-1][0] == 'summary'
        nums = list(map(int, rows[-1][1:]))
        assert nums[:5] == [410,818,a,b,2]
        wide = [list(map(int,row[1:])) for row in rows[:-1] if row[0] == 'wide']
        hits = [list(map(int,row[1:])) for row in rows[:-1] if row[0] == 'hit']
        assert len(wide) + len(hits) == nums[-2] and len(hits) == nums[-1]
        return nums, wide, hits

    with ThreadPoolExecutor(max_workers=options.jobs) as pool:
        results = list(pool.map(shard, ranges))
    controls, wide, hits = zip(*results)
    totals = [sum(row[i] for row in controls) for i in range(5,10)]
    kmin,kmax,n=410,818,549830
    expected_cells=sum(k-5 for k in range(kmin,kmax+1))
    expected_supports=sum((k-5)*(n-k-1)*(n-k)//2 for k in range(kmin,kmax+1))
    assert totals[:2] == [expected_cells,expected_supports]
    out = dict(palette=n,rank=[kmin,kmax],minimum_run=3,minimum_gap=2,
               length_pairs=totals[0],support_count=totals[1],first_starts=totals[2],
               uniform_near=totals[3],cubic_near=totals[4],shards=controls,
               uniform_only=[v for row in wide for v in row],hits=[v for row in hits for v in row])
    print(json.dumps(out,separators=(',',':')))


if __name__ == '__main__':
    main()
