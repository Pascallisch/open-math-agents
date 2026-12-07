# AE-C6: node census over all units (c6_nodes.count).  open5 = open three-prefix nodes, p6_bounded = bounded four-prefixes.
import c6_nodes as n
from multiprocessing import Pool
if __name__ == '__main__':
    U = n.units(); tot = {}
    with Pool(4) as p:
        for unit, st in p.imap_unordered(n.count, U):
            for k, v in st.items(): tot[k] = tot.get(k, 0) + v
    print('units', len(U)); print(tot)
