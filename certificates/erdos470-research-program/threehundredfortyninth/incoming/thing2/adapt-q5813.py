from pathlib import Path
from hashlib import sha256
import base64,gzip,io,json,re
here=Path(__file__).resolve().parent
raw=here/'second-prime-5813'
target=here/'q5813'
target.mkdir(exist_ok=True)
parts=sorted(raw.glob('data-5813-*.b64'))
assert len(parts)==12
payload=base64.b64decode(''.join(p.read_text().strip() for p in parts),validate=True)
assert sha256(payload).hexdigest()=='954e4db3f21caff96f3cb10d6564916a917539897136f31bdffea79165413ec7'
with gzip.GzipFile(fileobj=io.BytesIO(payload)) as f:
    b=f.read(16_000_001)
assert len(b)<16_000_001
files=json.loads(b)
prefix='erdos470-thing2-b1-second-prime-tail-'
assert all(re.fullmatch(prefix+r'(?:factors|witnesses-\d+)\.json|replay-5813\.cjs',k)
           and isinstance(v,str) for k,v in files.items())
assert len(files)==9
for k,v in files.items():
    dest=target/k
    if dest.exists(): assert dest.read_text()==v
    else: dest.write_text(v)
out=here.parents[2]/'threehundredfortyfirst/incoming/thing2/lower-floor-replay.cjs'
src=out.read_text()
assert '3n * 10n ** 32n' in src
assert src.count('q <= qMax')==2
s=src.replace('const minimumQ = 5851;','const minimumQ = 5813;').replace('q <= qMax','q <= Math.min(qMax,5813)')
i=s.index('const OUTPUT =');j=s.index('const heightFloor',i)
s=s[:i]+'''const OUTPUT = r => {
 const {closed,...summary}=r;
 console.log(JSON.stringify({...summary,secondPrime:5813},null,2));
 if (r.primePairs!==1||r.p2Cap!==5807||r.exactHits.length) throw Error("Unexpected result");
};
'''+s[j:]
(target/'director-replay.cjs').write_text(s)
(target/'DATA-SHA256SUMS').write_text(''.join(sha256((target/n).read_bytes()).hexdigest()+'  '+n+'\n' for n in sorted(files)))
facts=json.loads((target/(prefix+'factors.json')).read_text())
assert len(facts)==4500 and all(x['q']==5813 for x in facts)
print('Pinned archive verified and lower-floor replay prepared',len(facts),'factored windows')
