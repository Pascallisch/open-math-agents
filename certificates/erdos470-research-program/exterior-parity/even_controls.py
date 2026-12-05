from pathlib import Path
import runpy
here=Path(__file__).resolve().parent
check=runpy.run_path(str(here/'even_exteriors.py'))
# 11025=3² 5² 7², with genuine excess 921 and two exterior even powers.
# The mathematical property being planted is the exact equation.
bad,hits=check['solve'](921,1,(3,),[5,7],5)
assert not bad and (11025,921) in hits
nodes,found=check['finish_wide'](9,13,((5,25,25),),5,921)
assert (11025,921) in found
# All powers in this independent negative control are even, so E is odd.
nodes,found=check['finish_wide'](9,13,((5,25,25),),5,2)
assert not found
print('Planted full-curve, wide-interval and negative controls passed.')
