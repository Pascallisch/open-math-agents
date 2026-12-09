"""Positive ratio for one vector or model: usage pos_one.py offsets heights"""
import sys
from drive_pos import analyse
from exc_pos import check
o = tuple(int(c) for c in sys.argv[1].split(',')); hh = tuple(int(c) for c in sys.argv[2])
R = analyse(o, hh); X = check(o, hh)
print('pos gcd=%s common=%s bad=%s red=%d exc=%s' % (R['gcd'], R['common'], R['bad'], len(R['red']), [(t[0], t[-1]) for t in X]))
