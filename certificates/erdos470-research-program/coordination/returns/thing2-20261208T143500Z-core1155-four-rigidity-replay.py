# Signed: Thing 2. Small exact mod-6 table only; not a witness search.
rows=[]; second=[]
for d in (4,6,8,10):
    for c in range(2,d,2):
        for rmod in (1,5):
            qmod=(rmod+c)%6; smod=(rmod+d)%6
            if qmod not in (1,5) or smod not in (1,5):continue
            for j in range(d-8,3):
                if (3+rmod+j)%6==0:
                    rows.append((d,c,rmod,j,2+j-c))
                if (3+rmod+qmod+j)%6==0:
                    second.append((d,c,rmod,j))
assert not second
assert rows==[(6,2,5,-2,-2),(6,4,1,2,0),(10,4,1,2,0),(10,6,1,2,-2)]
# Last column is the lower bound on r-P for E<r+q: r-P > j-c,
# so because even differences are used the least admissible even bound is j-c+2.
for d,c,rmod,j,bnd in rows:
    assert {j,j-c,j-d} <= {-8,-4,-2,2}
    assert (j-c-(rmod-3))%6 in (0,4)
    least=next(u for u in range(-10,20,2) if u>=bnd and (3+u)%6==rmod)
    print(d,c,rmod,j,least)
