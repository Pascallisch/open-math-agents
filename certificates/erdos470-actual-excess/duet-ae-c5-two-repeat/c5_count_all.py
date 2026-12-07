# AE-C5 step 1: run c5_nodes.count over all units (4 workers) and print per-unit counts.
from multiprocessing import Pool
import c5_nodes as n
if __name__ == '__main__':
    U = n.units(); tot = {}
    with Pool(4) as p:
        for unit, st in p.imap_unordered(n.count, U):
            print('UNIT %d,%d %s' % (unit + (st,)), flush=True)
            for k, v in st.items(): tot[k] = tot.get(k, 0) + v
    print('TOTAL units=%d %s' % (len(U), tot))
