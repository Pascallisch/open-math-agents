"""Replay both inclusive support limits, keeping a compact primary transcript."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from small_parameter import upper
def main():
    tset=[t for t in range(13,10001,24) if t%5]
    tests=0;rows=[]
    for t in tset:
        for k in range(10,101,2):
            tests+=1
            if upper(k,t,1000,1):rows.append((t,k))
    final=[(t,k) for t,k in rows if upper(k,t,8000,2)]
    assert not final
    print('parameters',len(tset),'parameter/count cases',tests,'second-level cases',len(rows),'unresolved',len(final))
    print('second level',rows)
if __name__=='__main__':main()
