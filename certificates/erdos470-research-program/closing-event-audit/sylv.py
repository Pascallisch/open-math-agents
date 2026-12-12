# Chain of all-partial states with U-2D = -1: start S=(3,) U=3 D=2; if U-2D=-1 and q = 2D+1 is prime, add q: new diff = q(U-2D)+2D = -q+2D = -1.
# Then any closing x = p^a (p in S, a>=2) with q < x <= q^{b_q} for all other q in S, and unseen bases >= x, realises U-2D=-1.
def isp(n):
    if n<2: return False
    d=2
    while d*d<=n:
        if n%d==0: return False
        d+=1
    return True
S=[3]; U=3; D=2; out=[]
while True:
    out.append((tuple(S),U,D,U-2*D))
    q=2*D+1
    if not isp(q): break
    S.append(q); U*=q; D*=q-1
print('chain (stopped when 2D+1 is composite):')
for o in out: print(o, 'D digits', len(str(o[2])))
print('next 2D+1 =', 2*D+1, 'prime?', isp(2*D+1))
