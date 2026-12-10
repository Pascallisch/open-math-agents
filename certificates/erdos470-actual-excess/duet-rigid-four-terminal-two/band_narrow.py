"""Narrowing the positive-ratio band by splitting w = P/Delta^2 (E470-C1, proposed).  usage: band_narrow.py offsets caps [K]
Pieces I_i = (w_{i+1}, w_i] with w_i = 1201/2^i, i = 0..K-1, and a last piece [0, w_K].  jr_sharpw.py on w <= w_i gives
delta_i, P0_i and K_i with: for P >= P0_i, w <= w_i, v <= delta_i, every member, t > 0:  |j_b| <= Cj P/Delta and
|Z - r(w)| <= K_i v.  On I_i (w > w_{i+1}) one has v = 1/sqrt(w P) < 1/sqrt(w_{i+1} P) <= delta_i as soon as
P >= 1/(w_{i+1} delta_i^2).  So for P >= P0* = max_i max(P0_i, ceil(1/(w_{i+1} delta_i^2))) every point with w > w_K is
covered, and the only part of the region left is w <= w_K with v > delta_K:  the band Delta > delta_K P."""
import sys, subprocess, math
from fractions import Fraction as Fr
off, caps = sys.argv[1], sys.argv[2]; Kp = int(sys.argv[3]) if len(sys.argv) > 3 else 17
ws = [Fr(1201, 2**i) for i in range(Kp + 1)]
P0star = Fr(0); rows = []; arg = None
for i, w in enumerate(ws):
    r = subprocess.run(['python3', 'jr_sharpw.py', off, caps, '8000000', str(w)], capture_output=True, text=True)
    lines = r.stdout.splitlines()
    if not lines or 'PASS-SHARP' not in lines[-1]:
        print("piece w <= %s : FAIL %s" % (w, (lines[-1] if lines else r.stderr[-200:])), flush=True); sys.exit(1)
    dl_ = [l for l in lines if l.startswith('delta* exact')]
    sh = [l for l in lines if l.startswith('sharp: ')][0]; pz = [l for l in lines if l.startswith('sharp P0 exact')][0]
    dlt = Fr(dl_[0].split('=')[1].split('[')[0].strip()); P0i = Fr(pz.split('exact =')[1].split('[')[0].strip())
    need = P0i
    if i < Kp:
        cover = ws[i + 1]*dlt*dlt; need = max(need, Fr(math.ceil(1/cover)))
    if need > P0star: P0star, arg = need, (i, 'P0_i' if need == P0i else 'cover')
    Kl = sh.split('K (log10) = ')[1].split(' ;')[0]
    print("piece w <= %-12s log10 delta = %6.2f  log10 K = %s  log10 P0_i = %.2f  log10 cover = %s" % (w, math.log10(dlt), Kl, math.log10(P0i), "%.2f" % math.log10(float(need)) if i < Kp else '-'), flush=True)
    rows.append(dlt)
print("EXACT %s %s : P0* = %s (= ceil %d) ; attained at piece i = %d (w <= %s) by %s" % (off, caps, P0star, math.ceil(P0star), arg[0], ws[arg[0]], arg[1]))
print("RESULT %s %s : P0* (log10) = %.2f ; band left: Delta > delta_K P with delta_K = %s (log10 %.2f) ; PASS-BAND" % (off, caps, math.log10(P0star), rows[-1], math.log10(rows[-1])))
