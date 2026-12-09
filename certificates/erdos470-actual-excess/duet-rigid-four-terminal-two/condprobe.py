import sys
exec(open('jr_sharpw.py').read())
names = ['c/2Ce1', 'C0/Ce0', 'c^2/64C0Ce2', 'cf/2Cf', 'c1/2Ce_a1', 'c2/2Ce_a2', 'C0p/Ce_a0']
for dlt in (Fr(178, 10000), Fr(1, 20), Fr(1, 10)):
    out = []
    for nm, (num, b_) in zip(names, ((c/2, bt[1]), (C0, bt[0]), (c*c/(64*C0) if C0 else None, bt[2]), (cf/2, btf[0]), (c1/2, bt1[0]), (c2/2, bt2[0]), (C0p, bt0[0]))):
        ce = Ce_at(b_, dlt) if num is not None else 0
        out.append("%s=%.3g" % (nm, float(num/ce) if ce else float('inf')))
    print(float(dlt), " ".join(out))
print("c", float(c), "C0", float(C0), "c1", float(c1), "C0p", float(C0p))
