from hashlib import sha1,sha256
from pathlib import Path
import json, subprocess
here=Path(__file__).resolve().parent
sha='ec12a26c031da8cd6936983b78330165ffd06f3c'
prefix='certificates/erdos470-research-program/coordination/returns/thing2-20261207T013400Z-'
blobs=subprocess.check_output(['gh','api',f'repos/Pascallisch/open-math-agents/git/trees/{sha}?recursive=1','--jq','[.tree[]|select(.type=="blob" and (.path|contains("thing2-20261207T013400Z-")))|{path,size,sha}]'],timeout=20)
rows=json.loads(blobs)
assert len(rows)==13
for i in range(0,len(rows),5):
    group=rows[i:i+5]
    assert all(x['path'].startswith(prefix) and 0<x['size']<1_500_000 for x in group)
    tags=[f'a{j}' for j in range(len(group))]
    args=','.join('$'+k+':String!' for k in tags)
    body=' '.join(k+':object(expression:$'+k+'){... on Blob{text oid}}' for k in tags)
    q='query('+args+'){repository(owner:"Pascallisch",name:"open-math-agents"){'+body+'}}'
    cmd=['gh','api','graphql','-f','query='+q]
    for k,x in zip(tags,group): cmd.extend(['-f',k+'='+sha+':'+x['path']])
    got=json.loads(subprocess.check_output(cmd,timeout=25))['data']['repository']
    for k,x in zip(tags,group):
        b=got[k]['text'].encode()
        assert len(b)==x['size'] and sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()==got[k]['oid']==x['sha']
        loc=here/x['path'][len(prefix):]
        loc.parent.mkdir(parents=True,exist_ok=True)
        if loc.is_file():assert loc.read_bytes()==b
        else:loc.write_bytes(b)
paths=[here/x['path'][len(prefix):] for x in rows]
(here/'ORIGINAL-SHA256SUMS').write_text(''.join(sha256(p.read_bytes()).hexdigest()+'  '+str(p.relative_to(here))+'\n' for p in sorted(paths)))
print(len(paths),'source bytes hash-checked to pinned Git objects',sum(x['size'] for x in rows),'bytes')
