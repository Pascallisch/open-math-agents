#!/usr/bin/env python3
"""Same exact core but different cutoffs and no discrete-u or q screen."""
from pathlib import Path
import runpy,sys
p=Path(__file__).with_name('refine-discrete-v3.py')
sys.argv=[str(p),'63','81']
d=runpy.run_path(str(p))
d['main'].__globals__['discrete']=lambda l,h,Z: True
print('alternate exact replay: 2^63, 2^81 with discrete-u screening disabled',flush=True)
assert not d['main']()
