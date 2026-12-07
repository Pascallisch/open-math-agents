"""Decode collaborator certificates as data, without executing unpackers."""
from pathlib import Path
from hashlib import sha256
import ast,base64,gzip,json,re
here=Path(__file__).resolve().parent
template=here.parents[2]/'threehundredfortyfirst/incoming/thing2/lower-floor-replay.cjs'
src=template.read_text()
assert '3n * 10n ** 32n' in src
allowed=re.compile(r'erdos470-thing2-b1-second-prime-tail-(?:factors|witnesses-\d+)\.json|replay-\d+\.cjs')
for q,key in ((5843,'1b104218'),(5827,'8418eeea'),(5821,'5a8fefb8')):
    raw=here/key
    assert (raw/'ARCHIVED-SHA256SUMS').is_file()
    d=here/('q'+str(q))
    d.mkdir(exist_ok=True)
    for p in sorted(raw.glob('unpack-*.py')):
        stanza=ast.parse(p.read_text())
        matches=[x.value for x in stanza.body if isinstance(x,ast.Assign)
                 and any(isinstance(k,ast.Name) and k.id=='PAYLOAD' for k in x.targets)]
        assert len(matches)==1
        filemap=json.loads(gzip.decompress(base64.b64decode(ast.literal_eval(matches[0]))))['files']
        for n,t in filemap.items():
            assert allowed.fullmatch(n) and isinstance(t,str)
            out=d/n
            if out.exists():assert out.read_text()==t
            else:out.write_text(t)
    for p in raw.glob('*.json'):
        if not allowed.fullmatch(p.name):continue
        f=d/p.name
        if f.exists():assert f.read_bytes()==p.read_bytes()
        else:f.write_bytes(p.read_bytes())
    files=sorted(p.name.split('second-prime-tail-')[1] for p in d.glob('*witness*.json'))
    f=next(d.glob('*factors.json'))
    facts=json.loads(f.read_text())
    assert facts and all(r['q']==q for r in facts)
    assert files
    for f in files:
        dct=json.loads((d/('erdos470-thing2-b1-second-prime-tail-'+f)).read_text())
        for p,X in dct:
            assert p==str(int(p)) and len({int(q) for q,e,a in X})==len(X)
    t=src.replace('const minimumQ = 5851;',f'const minimumQ = {q};')
    assert t.count('q <= qMax')==2
    t=t.replace('q <= qMax',f'q <= Math.min(qMax,{q})')
    i=t.index('const OUTPUT ='); j=t.index('const heightFloor',i)
    t=t[:i]+f'''const OUTPUT = result => {{
      const {{closed, ...summary}}=result;
      if (result.exactHits.length || result.primePairs!==1) {{
        console.log(JSON.stringify({{...summary, secondPrime:{q}}},null,2));
        throw Error("Unexpected ordered pair or prefix count");
      }}
      console.log(JSON.stringify({{...summary, secondPrime:{q}}},null,2));
    }};
'''+t[j:]
    a='const proofs = Array.from({length:7}, (_,i) => read("witnesses-" + (i+1) + ".json")).flat();'
    assert t.count(a)==1
    t=t.replace(a,'const proofs = '+json.dumps(files)+'.map(read).flat();')
    (d/'director-replay.cjs').write_text(t)
    names=sorted(d.glob('*.json'))
    (d/'DATA-SHA256SUMS').write_text('\n'.join(sha256(f.read_bytes()).hexdigest()+'  '+f.name for f in names)+'\n')
    print(q,len(facts),'factor windows;', len(files), 'witness files')
