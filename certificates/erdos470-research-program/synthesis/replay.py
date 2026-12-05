from index_gap import test
from smooth_square import run
run()
for threshold, excess, expected in [(524287,10,None),(1048576,None,None),(524287,6,True),(524287,18,True)]:
    count, witness = test(threshold,excess)
    assert (witness is None) == (expected is None)
    print('floor',threshold,'excess filter',excess,'boxes',count,'index witness',witness)
