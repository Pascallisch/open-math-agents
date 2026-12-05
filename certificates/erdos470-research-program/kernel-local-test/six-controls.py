import runpy
from pathlib import Path
f=runpy.run_path(str(Path(__file__).with_name('six-no-five.py')))['search']
S=(3,7,11,37,41)
for E,expected in [(302022,((3,3),(7,2),(11,1),(37,1),(41,1),(89,1))),
                   (37978206,((3,3),(7,1),(11,2),(37,1),(41,1),(47,2)))]:
    hits,stats=f(S,E)
    assert expected in hits
    print(E,hits,stats['nodes'])
