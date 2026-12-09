"""Card-ready cost for (2,3),(3,2) b=1 K=42..56 on the numba v2 fast path (frac 4), single core at nice 19.
Model: sec(K) = t37 * W_K / 2^37 using the measured 2^37-slice timings (bench2.json, frac4), checked against measured K=42..44 boxes."""
import json, math
U=json.load(open('../replay/UNCOVERED_b1.json'))['uncovered']
B={tuple(r['pair']):r['fast_frac4']['sec'] for r in json.load(open('bench2.json'))}
NP={(2,3):14.25,(3,2):25.92}
meas={}
for f in ['f23_42_44.jsonl','f32_42_43.jsonl','f32_44.jsonl']:
    for l in open(f):
        try: r=json.loads(l); meas[(tuple(r['pair']),r['K'])]=r['sec']
        except Exception: pass
rows=[]; tot={}
for pr in [(2,3),(3,2)]:
    cum=0
    for bx in U[str(list(pr))]:
        K=bx['K']
        if K<42: continue
        W=bx['q'][1]-bx['q'][0]+1; sec=B[pr]*W/2**37; cum+=sec
        rows.append((pr,K,round(math.log2(W),1),sec/3600,cum/3600,NP[pr]*W/2**37/3600,meas.get((pr,K))))
    tot[pr]=cum/3600
print('| pair | K | log2 W | fast core-h | cumulative core-h | numpy core-h | measured sec |')
print('|---|---|---|---|---|---|---|')
for pr,K,lw,h,c,nh,ms in rows: print('| %s | %d | %.1f | %.3g | %.3g | %.3g | %s |'%(pr,K,lw,h,c,nh,ms if ms is not None else '-'))
print('TOTAL fast core-h:',{str(k):round(v,1) for k,v in tot.items()})
for pr,K,lw,h,c,nh,ms in rows:
    if ms: print('model check',pr,K,'model %.0fs measured %.0fs'%(h*3600,ms))
