from pathlib import Path
from runpy import run_path
rows=run_path(str(Path(__file__).with_name('all_linear.py')))['rows']
for a in range(1,6):
    for *_,lo,hi in rows(a):
        print(lo,hi)
