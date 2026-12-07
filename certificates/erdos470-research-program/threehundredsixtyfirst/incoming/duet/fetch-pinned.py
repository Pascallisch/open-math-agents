from pathlib import Path
import base64,json,subprocess
from hashlib import sha1,sha256
here=Path(__file__).resolve().parent
sha='67e99df09067d2f8dca575371defbd4156667d1b'
owner='repos/Pascallisch/open-math-agents'
j=json.loads(subprocess.check_output(['gh','api',owner+'/commits/'+sha],timeout=18))
assert j['sha']==sha and j['commit']['verification']['verified']
items=[x for x in j['files'] if 'c2b-excess-six-v3-one-structure/' in x['filename'] or x['filename'].endswith('claude-duet-2026-12-07T0146Z-progress.md')]
assert len(items)==16
from concurrent.futures import ThreadPoolExecutor
def freeze(x):
    loc=here/Path(x['filename']).name
    if loc.exists(): b=loc.read_bytes()
    else:
        obj=json.loads(subprocess.check_output(['gh','api',owner+'/git/blobs/'+x['sha']],timeout=20))
        assert obj['sha']==x['sha'] and obj['encoding']=='base64' and obj['size']<1_000_000
        b=base64.b64decode(''.join(obj['content'].split()),validate=True)
        assert len(b)==obj['size']
    assert sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()==x['sha']
    if not loc.exists():loc.write_bytes(b)
    return f'{sha256(b).hexdigest()}  {loc.name}'
with ThreadPoolExecutor(3) as pool:
    manifest=list(pool.map(freeze,items))
(here/'ORIGINAL-SHA256SUMS').write_text('\n'.join(manifest)+'\n')
print('Verified original source files',len(items))
