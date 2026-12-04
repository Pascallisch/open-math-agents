"""Replay the four distinct order-13 systems for all small positive and negative offsets."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import subprocess
import sys


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('solver',type=Path)
    parser.add_argument('--wide',action='store_true',help='Check ten magnitudes from abundancy 1999/1000.')
    parser.add_argument('--jobs',type=int,default=1)
    args=parser.parse_args()
    here=Path(__file__).parent
    solver=args.solver.resolve()
    flags=['--abundancy-floor','1999/1000'] if args.wide else []
    def replay(positive):
        cards=[]
        for d in (-positive,positive):
            cards.append(subprocess.check_output(
                [sys.executable,'cancellation_E18_menu_cards.py','--excess',str(d),*flags],cwd=here))
        assert cards[0]==cards[1]
        result=subprocess.check_output([solver],input=cards[0]).decode().splitlines()
        assert len(result)==1 and result[0].startswith('counts ')
        _,nodes,leaves,hits=result[0].split()
        assert hits=='0'
        return dict(offset_absolute=positive,nodes=int(nodes),leaves=int(leaves),survivors=0,
                    omitted_budget=int(cards[0].splitlines()[0].split()[1]),
                    signed_card_sha256=hashlib.sha256(cards[0]).hexdigest())
    magnitudes=(6,12,18,24,36,48,54,66,72,78) if args.wide else (6,12,18,24)
    with ThreadPoolExecutor(max_workers=args.jobs) as executor:
        reports=list(executor.map(replay,magnitudes))
    plant=subprocess.check_output([sys.executable,'cancellation_E18_menu_cards.py','--plant',*flags],cwd=here)
    check=subprocess.check_output([solver],input=plant).decode().splitlines()
    inputs=[json.loads(line)[0] for line in (here/'cancellation-E18-thirteen-six-blocks.jsonl').read_text().splitlines()]
    expected=set(inputs)-{18379,19309,19927}
    assert len(check)==2 and check[0].split()[0]=='solution'
    assert set(map(int,check[0].split()[1:]))==expected and int(check[1].split()[-1])==1
    print(json.dumps(dict(abundancy_floor='1999/1000' if args.wide else '2-24/B',
                          systems=reports,plant_inputs=len(expected),plant_solutions=1,
                          plant_counts=check[1]),separators=(',',':')))


if __name__=='__main__':
    main()
