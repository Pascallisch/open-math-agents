"""Exhaust a specified interval of the fifth cofactor prime for a=6."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from collections import Counter
import focus19

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    low,high=map(int,sys.argv[1:])
    m,s=1463*61,1920*62
    focus19.audit.two=focus19.terminal
    qs=[q for q in focus19.eligible(729*m,1093*s,61,4) if low<=q<=high]
    for band in sorted({q//1000 for q in qs},reverse=True):
        totals=Counter(); cross=Counter()
        values=[q for q in qs if q//1000==band]
        for q in reversed(values):
            c,ind=focus19.both(6,m*q,s*(q+1),q,3)
            totals.update(c);cross.update(ind)
        print('fifth interval',max(low,1000*band),min(high,1000*band+999),'primes',len(values),
              'terminal prefixes',totals['fixed',2],'direct checks',cross['direct tests'],
              'sum tests',cross['sum tests'],'product tests',cross['product tests'],flush=True)
