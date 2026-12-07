"""Post a director-curated assignment in reply to an immutable research return."""
from datetime import datetime, timezone
import fcntl
import base64
import json
from pathlib import Path
import re
from runpy import run_path
import sys
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
PUBLIC = 'https://github.com/Pascallisch/open-math-agents'
RETURNS = 'certificates/erdos470-research-program/coordination/returns/'
API = run_path(str(ROOT/'issue_cards.py'))['api']

def deliver(packet):
    role = packet['agent']
    sha = packet['source_commit']
    filename = packet['return_file']
    if role not in ('duet', 'posca', 'dot', 'thing2') or not re.fullmatch('[0-9a-f]{40}', sha):
        raise ValueError('unknown role or invalid commit')
    if Path(filename).name != filename or not filename.endswith('.md'):
        raise ValueError('expected an immutable return file')
    source = PUBLIC+'/blob/'+sha+'/'+RETURNS+filename
    immutable = API('contents/'+RETURNS+quote(filename)+'?ref='+sha)
    saved = ROOT/'evidence'/(role+'-'+sha[:12]+'-'+filename)
    if base64.b64decode(immutable['content']) != saved.read_bytes():
        raise ValueError('source differs from frozen return')
    receipt_id = 'Director receipt for '+filename+' at '+sha[:12]
    body = receipt_id+'\n\n'+packet['message'].rstrip()+'\n\nCodex, research director.'
    with (ROOT/'evidence'/'handoff-register.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        ledger = ROOT/'evidence'/'return-handoffs.json'
        journal = json.loads(ledger.read_text())
        old = next((item for item in journal['handoffs'] if source in item['sources']), None)
        if old:
            print('already receipted',old['card'])
            return
        page = 1
        receipt = None
        while True:
            comments = API(f'commits/{sha}/comments?per_page=100&page={page}')
            matches = [c for c in comments if c.get('body','').split('\n',1)[0] == receipt_id]
            if matches:
                receipt = matches[0]
                if receipt.get('body') != body:
                    raise ValueError('inspect existing receipt with different wording')
                break
            if len(comments)<100:
                break
            page += 1
        if receipt is None:
            receipt = API('commits/'+sha+'/comments','POST',{'body':body})
        if API('comments/'+str(receipt['id']))['body'] != body:
            raise RuntimeError('hand-off readback did not match')
        row={k:packet[k] for k in ('agent','source_commit','received','next_assignment','recipient_status','review')}
        row.update(sources=[source],card=receipt['html_url'],issued_at=receipt['created_at'],
                   dispatch_status='issued and read back on originating commit')
        journal['handoffs'].append(row)
        tmp=ledger.with_suffix('.tmp')
        tmp.write_text(json.dumps(journal,indent=2,ensure_ascii=False)+'\n')
        tmp.replace(ledger)
        print(receipt['html_url'],flush=True)
if __name__=='__main__':
    for arg in sys.argv[1:]:
        deliver(json.loads(Path(arg).read_text()))
