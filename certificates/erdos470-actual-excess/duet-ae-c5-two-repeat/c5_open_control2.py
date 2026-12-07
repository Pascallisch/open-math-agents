# AE-C5 open-node control 2: a planted HIGH solution with s below s_top (s = 60013, s_top = 60018), so it can only be
# found by the 1D lemma, not by the corner solve.  Same generic plant as c5_open_control.py.
import sys
sys.path.insert(0, '../aec4')
import c5_open as o, c5_term as t
from c5_open_control import plant5_small, adm
o.K = 1; t.K = 1
pre5 = [967, 991, 997, 1033, 1051]
s, X, a, Y, b = adm(60000), 1103, 2, 1109, 2
A, B = plant5_small(s, X, a, Y, b)
D = A * X * Y - B * (X - 1) * (Y - 1)
print('s =', s, 's_top =', (A * X * Y - 1) // (-D))
st = o.new_st(); hits = []; low = []
o.open_node(A, B, pre5, st, hits, low)
print('HIGH found:', (s, X, a, Y, b) in [tuple(int(v) for v in h) for h in hits], hits[:5],
      {k: v for k, v in st.items() if k != 'tstats'})
