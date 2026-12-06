from pathlib import Path
P=Path
sel={tuple(map(int,z.split()[0].split('-'))) for z in P('rank13-223-high-select.txt').read_text().splitlines()}
cover=set()
rows=[]
for row in (tuple(map(int,z.split())) for z in P('rank13-alternate-223-plan.txt').read_text().splitlines()):
 a,b,c,d,e,f=row
 if (a,c) in sel and a==b and c==d:
  assert e>=c+2
  cover.add((a,c))
  if e>=8000000:continue
  f=min(f or 7999999,7999999)
  row=a,b,c,d,e,f
 rows.append(row)
assert cover==sel
P('rank13-alternate-223-rebalanced-plan.txt').write_text(''.join(' '.join(map(str,row))+'\n' for row in rows))
