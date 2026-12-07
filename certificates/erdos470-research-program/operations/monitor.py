"""Collect GitHub return files and commit comments for the external research agents."""
import base64
from datetime import datetime, timezone
import fcntl
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import quote
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent
WORK = HERE.parent.parent
REPO = 'Pascallisch/open-math-agents'
ANCHOR = 'ee40bf661fbb13fcf431a97d434d1897f200ec52'
BRANCHES = {'Posca':'research/erdos470-grok','Claude Duet':'research/erdos470-claude','Dot':'research/erdos470-dot','Gem':'research/erdos470-gem','Thing 2':'research/erdos470-thing2'}
BASELINE = {'Posca':'fe5be2f408d46dbf80df08ef17a3fe5f66e547d4','Claude Duet':'7a5c285711da0f971d4732895d998d473cd2b603','Dot':'7063a201e071caf6dbfe2329bd4ad9caf2dd7376','Gem':'6c7bc8f8475ac08b78eb1e4a3c83e3618a68eeaa','Thing 2':'71de3e8600a34f5ad5f5713ff24ff45dbc92a61e'}
IDS = {'Posca':'E470-P1','Claude Duet':'E470-C1','Dot':'E470-R1','Gem':'E470-G1','Thing 2':'E470-T2'}
ROUTES = {'Posca':'existence_terra_high_overnight','Claude Duet':'existence_terra_high_overnight','Dot':'nonexistence_i_terra_high_overnight','Gem':'director','Thing 2':'nonexistence_ii_terra_high_overnight'}
RETURNS = 'certificates/erdos470-research-program/coordination/returns/'
EVENTS = {'ACK','PROGRESS','RESULT','BLOCKED','STATUS','REPORT'}
API = 'repos/'+REPO
def now():return datetime.now(timezone.utc).isoformat()
def read(path,default):return json.loads(path.read_text()) if path.is_file() else default

def api(path):
    url='https://api.github.com/'+path
    try:
        req=Request(url,headers={'User-Agent':'erdos470-research-mailbox','Accept':'application/vnd.github+json','Cache-Control':'no-cache'})
        with urlopen(req,timeout=9) as response:return json.load(response)
    except (OSError,ValueError):
        result=subprocess.run(['gh','api',path],capture_output=True,text=True,timeout=14)
        if result.returncode:
            raise RuntimeError('GitHub did not return '+path.split('?')[0])
        return json.loads(result.stdout)

def pages(path, key=None):
    addition='&' if '?' in path else '?'
    page=1
    while True:
        item=api(f'{path}{addition}per_page=100&page={page}')
        rows=item[key] if key is not None else item
        if not isinstance(rows,list):raise ValueError('expected paginated array')
        yield from rows
        if len(rows)<100:return
        page+=1

def classify(body, branch_owner=None):
    fields={k.lower():v.strip() for k,v in re.findall(r'(?im)^\s*(?:[-*]\s+)?(Agent|Event|Assignment|Card|UTC):[ \t]*([^\r\n]+)$',body)}
    agent=fields.get('agent','')
    agent={'posca':'Posca','grok':'Posca','duet':'Claude Duet','claude duet':'Claude Duet','dot':'Dot','gem':'Gem','google gemini':'Gem','thing 2':'Thing 2','thing2':'Thing 2','thing 1':'Dot','thing1':'Dot'}.get(agent.casefold(),agent)
    if agent.casefold()=='posca / grok bot / team existence':agent='Posca'
    card=fields.get('card','')
    card_ref=re.fullmatch(r'(?i)(?:commit )?([0-9a-f]{7,40})(?:, [^\r\n]+| \([^\r\n]+)?',card)
    if card_ref:card=card_ref.group(1)
    raw_event=fields.get('event','')
    label=re.fullmatch(r'([A-Za-z]+)(?:\s*\([^()\r\n]+\))?',raw_event)
    et=(label.group(1) if label else raw_event).upper()
    matched=(agent in IDS and (branch_owner is None or branch_owner==agent)
             and et in EVENTS and fields.get('assignment')==IDS[agent]
             and bool(re.fullmatch(r'[0-9a-fA-F]{7,40}', card)) and bool(fields.get('utc')))
    return {'reported_agent':agent,'reported_event':et,'assignment':fields.get('assignment'),
            'card':card,'reported_utc':fields.get('utc'),
            'route':ROUTES.get(branch_owner or agent,'director'),
            'review':'self-attributed return awaiting director review' if matched else 'manual attribution/triage required',
            'excerpt':body[:1100], 'return_digest':hashlib.sha256(body.strip().encode()).hexdigest()}

def store_event(state, key, data):
    state['events'].setdefault(key,{'first_seen':now(),**data})

def check_comments(state):
    import runpy
    checker=runpy.run_path(str(HERE/'checker_watch.py'))['github_reply']
    test=read(HERE/'transport-receipt.json',{})
    for c in pages(f'{API}/commits/{ANCHOR}/comments'):
        text=c.get('body') or ''
        fingerprint=hashlib.sha256(text.encode()).hexdigest()[:16]
        key=f"comment-{c['id']}-{fingerprint}"
        review=classify(text)
        if c['id']==test.get('id') and text.startswith('E470 transport check by the research director, December 3'):
            review={'review':'director transport control','route':'director'}
        outgoing_notes=(HERE.parent/'actual-excess-directive'/'evidence').glob('mailbox-*.json')
        if any(c.get('id')==read(note,{}).get('id') for note in outgoing_notes):
            review={'review':'director delivery','route':'director'}
        store_event(state,key,{'kind':'commit comment','url':c['html_url'],'github_utc':c['updated_at'],**review})
        checker(state,c,ANCHOR)
    state['last_comments_check']=now()

def known_outgoing():
    # A prepared SHA is treated as outgoing only when the same SHA is observed on GitHub.
    return {json.loads(p.read_text())['commit'] for pattern in ('published-*.json','prepared-*.json') for p in WORK.glob(pattern)}

def director_receipt(sha):
    for pattern in ('published-*.json','prepared-*.json'):
        for path in WORK.glob(pattern):
            entry=read(path,{})
            if entry.get('commit')==sha:return entry
    return {}

def cached_returns(owner, sha):
    """Recover an immutable return from native Git when the REST diff is still empty."""
    directory={'Posca':'git-incoming-grok','Dot':'git-return-dot-recovery','Claude Duet':'git-incoming-claude','Gem':'git-racegemcoord','Thing 2':'git-racecfseparation'}[owner]
    repo=WORK/directory
    if not repo.is_dir() or not re.fullmatch('[0-9a-f]{40}',sha):return None
    cmd=['git','-C',str(repo)]
    header=subprocess.run(cmd+['cat-file','commit',sha],capture_output=True,timeout=5)
    parents=re.findall(rb'^parent ([0-9a-f]{40})$',header.stdout.split(b'\n\n',1)[0],re.M)
    if not parents:return None
    paths=subprocess.run(cmd+['diff','--no-renames','--diff-filter=AMT','--name-only','-z',parents[0].decode(),sha,'--',RETURNS],capture_output=True,timeout=8)
    if paths.returncode:return None
    result={}
    for name in paths.stdout.rstrip(b'\0').split(b'\0'):
        if not name:continue
        path=name.decode()
        if not path.startswith(RETURNS) or not path.endswith('.md'):continue
        raw=subprocess.check_output(cmd+['show',sha+':'+path],timeout=8)
        if len(raw)>100000:raise RuntimeError('Large return needs individual review.')
        result[path]=raw.decode('utf-8',errors='replace')
    return result

def linear_commit_history(rows, old, head):
    """Confirm a bounded list of exact, single-parent commits without Compare patches."""
    by_sha={item['sha']:item for item in rows}
    if len(rows)!=len(by_sha):
        raise RuntimeError('Duplicate commit rows in branch history')
    cursor=head
    chain=[]
    while cursor!=old:
        if cursor in chain or cursor not in by_sha or len(chain)>=100:
            raise RuntimeError('Cannot establish a complete bounded linear history')
        parents=by_sha[cursor]['parents']
        if len(parents)!=1 or not re.fullmatch('[0-9a-f]{40}',parents[0]['sha']):
            raise RuntimeError('Branch ancestry is not single-parent; cannot use list fallback')
        chain.append(cursor)
        cursor=parents[0]['sha']
    if not chain:
        raise RuntimeError('Empty branch history')
    return list(reversed(chain))

def branch_history(owner, branch, old, head):
    """Use Git's ancestry graph when GitHub has not indexed a new branch comparison."""
    directory={'Posca':'git-incoming-grok','Dot':'git-return-dot-recovery','Claude Duet':'git-incoming-claude','Gem':'git-racegemcoord','Thing 2':'git-racecfseparation'}[owner]
    cmd=['git','-C',str(WORK/directory)]
    if not all(re.fullmatch('[0-9a-f]{40}',s) for s in (old,head)):
        raise ValueError('Invalid branch observation for '+owner)
    def native():
        if subprocess.run(cmd+['cat-file','-e',head+'^{commit}'],capture_output=True,timeout=5).returncode:
            fetch=cmd+['-c','credential.helper=','-c','credential.helper=!gh auth git-credential',
                       '-c','http.version=HTTP/1.1','fetch','--no-tags','https://github.com/'+REPO+'.git','refs/heads/'+branch]
            subprocess.run(fetch,capture_output=True,check=True,timeout=30)
        header=subprocess.check_output(cmd+['cat-file','commit',head],timeout=5).split(b'\n\n',1)[0]
        if re.findall(rb'^parent ([0-9a-f]{40})$',header,re.M)==[old.encode()]:
            return [head]
        subprocess.run(cmd+['merge-base','--is-ancestor',old,head],capture_output=True,check=True,timeout=5)
        result=subprocess.check_output(cmd+['rev-list','--topo-order','--reverse',old+'..'+head],text=True,timeout=5).splitlines()
        if not result or result[-1]!=head:
            raise RuntimeError('Incomplete native branch ancestry for '+owner)
        return result
    try:
        return native()
    except (OSError,subprocess.SubprocessError):
        path=f'{API}/compare/{old}...{head}'
        try:
            compare=api(path+'?per_page=100&page=1')
        except (OSError,subprocess.SubprocessError,RuntimeError):
            # Large artifact batches can make Compare fail while commit metadata
            # works. Validate every parent edge before recording any advance.
            rows=api(f'{API}/commits?sha={head}&per_page=100&page=1')
            return linear_commit_history(rows,old,head)
        if compare['status']!='ahead' or compare['merge_base_commit']['sha']!=old:
            raise RuntimeError('branch history needs director reconciliation for '+owner)
        commits=compare['commits'] if compare['total_commits']<=100 else list(pages(path,'commits'))
        if len(commits)!=compare['total_commits'] or not commits or commits[-1]['sha']!=head:
            raise RuntimeError('Incomplete API branch ancestry for '+owner)
        return [c['sha'] for c in commits]

def check_commit(state, owner, sha, outbound):
    url=f'https://github.com/{REPO}/commit/{sha}'
    if sha not in outbound:
        store_event(state,'commit-'+sha,{'kind':'new branch commit','url':url,'owner':owner,
                    'route':ROUTES[owner],'review':'manual attribution/triage required'})
    # Verified director receipts give the full changed-file list even when a fresh
    # GitHub commit-diff response has not finished indexing.
    receipt=director_receipt(sha) if sha in outbound else {}
    deferred=state.setdefault('unindexed_commits',{})
    cached=cached_returns(owner,sha) if not receipt else None
    if receipt:
        files=[{'filename':p,'status':'modified'} for p in receipt['files']]
    elif cached is not None:
        files=[{'filename':p,'status':'modified'} for p in cached]
    else:
        files=list(pages(f'{API}/commits/{sha}', 'files'))
        if not files:
            deferred.setdefault(sha,{'owner':owner,'first_seen':now()})
            return
    deferred.pop(sha,None)
    for f in files:
        path=f['filename']
        if not path.startswith(RETURNS) or f['status']=='removed' or not path.endswith('.md'):continue
        try:
            if cached is not None:
                body=cached[path]
            else:
                file=api(f'{API}/contents/{quote(path,safe="/")}?ref={sha}')
                if file.get('encoding')!='base64' or file.get('size',0)>100000:raise ValueError('content needs manual review')
                body=base64.b64decode(file['content']).decode('utf-8',errors='replace')
        except (RuntimeError,ValueError,OSError,subprocess.TimeoutExpired):
            query='query($s:String!){repository(owner:"Pascallisch",name:"open-math-agents"){object(expression:$s){... on Blob{oid text}}}}'
            reply=subprocess.run(['gh','api','graphql','-f','query='+query,'-f','s='+sha+':'+path],capture_output=True,text=True,timeout=15,check=True)
            blob=json.loads(reply.stdout)['data']['repository']['object']
            if not blob or blob.get('text') is None:raise RuntimeError('Return blob needs review for '+owner)
            body=blob['text']
        result=classify(body,owner)
        if sha in outbound:
            result={'review':'director transport control' if path.split('/')[-1].startswith('director-control-') else 'director delivery','route':ROUTES[owner]}
        store_event(state,'file-'+sha+'-'+path,{'kind':'role-branch return','owner':owner,
                     'url':f'https://github.com/{REPO}/blob/{sha}/{path}',**result})
    if sha in outbound:state['seen_outgoing'][sha]=owner

def check_refs(state):
    refs=api(f'{API}/git/matching-refs/heads/research/erdos470')
    table={r['ref']:r['object']['sha'] for r in refs}
    outgoing=known_outgoing()
    for sha,entry in list(state.get('unindexed_commits',{}).items())[:3]:
        check_commit(state,entry['owner'],sha,outgoing)
    for owner,branch in BRANCHES.items():
        head=table['refs/heads/'+branch]
        old=state['heads'].get(owner,BASELINE[owner])
        receipt=director_receipt(head) if head in outgoing else {}
        if head==old:
            state['heads'].setdefault(owner,old)
            missing=any(p.startswith(RETURNS) and 'file-'+head+'-'+p not in state['events'] for p in receipt.get('files',[]))
            if missing:check_commit(state,owner,head,outgoing)
            continue
        if receipt.get('parent')==old and receipt.get('branch')==branch:
            check_commit(state,owner,head,outgoing)
            state['heads'][owner]=head
            continue
        for sha in branch_history(owner,branch,old,head):
            check_commit(state,owner,sha,outgoing)
        state['heads'][owner]=head
    state['last_branches_check']=now()

def run():
    # This script is invoked by both the singleton passive watcher and the hourly director.
    guardian=WORK.parent/'rejoin-20261202T1721'/'lead_guard.py'
    if guardian.is_file():
        subprocess.run([sys.executable,'-BI',str(guardian),'--ensure'],timeout=10,check=True,stdout=subprocess.DEVNULL)
    # The independent observer tails confirmed sender receipts and never sends a beat.
    with (HERE/'community-observer.log').open('a') as community_log:
        subprocess.Popen([sys.executable,'-BI',str(HERE/'community.py'),
                          '--hourly' if '--hourly' in sys.argv else '--ensure'],
                         start_new_session=True,stdin=subprocess.DEVNULL,
                         stdout=community_log,stderr=community_log)
    with (HERE/'monitor.lock').open('a') as lock:
        try:fcntl.flock(lock,fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:return
        dest=HERE/'mailbox-state.json'
        st=read(dest,{'heads':dict(BASELINE),'events':{},'seen_outgoing':{}})
        errors=[]
        checks=[check_comments,check_refs]
        if '--hourly' in sys.argv:
            import runpy
            checker=runpy.run_path(str(HERE/'checker_watch.py'))
            def check_external_checker(state):
                checker['check_hourly'](state,pages)
            checks.append(check_external_checker)
        for fn in checks:
            try:fn(st)
            except (OSError,ValueError,KeyError,RuntimeError,AssertionError,subprocess.SubprocessError) as e:
                errors.append(fn.__name__+' '+str(e)[:170])
        st['checked']=now();st['errors']=errors
        tmp=dest.with_suffix('.tmp');tmp.write_text(json.dumps(st,indent=2)+'\n');tmp.replace(dest)
        reviews=read(HERE/'reviewed-returns.json',{})
        pending=[(ROUTES.get(e.get('owner') or e.get('reported_agent'),e.get('route')),k) for k,e in st['events'].items() if e['review'] not in ('director transport control','director delivery') and k not in reviews]
        # The -I launcher isolates sys.path, so load the local sibling explicitly.
        import runpy
        try:
            runpy.run_path(str(HERE/'thing2_contact.py'))['run'](st)
        except (OSError, ValueError, subprocess.SubprocessError) as exc:
            errors.append('Thing 2 receipt requires review: '+type(exc).__name__)
        handoffs=runpy.run_path(str(HERE/'handoff_review.py'))['run'](st)
        update=runpy.run_path(str(HERE/'participation.py'))['refresh']
        due=update(hourly='--hourly' in sys.argv)
        print(json.dumps({'at':st['checked'],'pending':pending,'contact_review_due':due,'handoff_review_due':handoffs,'transport_controls':sum(e['review']=='director transport control' for e in st['events'].values()),'errors':errors}))
        if errors:raise SystemExit(1)

if __name__=='__main__':
    if sys.argv[1:]==['--self-test']:
        template='Agent: {}\nEvent: {}\nAssignment: {}\nCard: abc1234\nUTC: 2026-12-04T02:00:00Z\n'
        for agent,ident in IDS.items():
            for event in EVENTS:
                out=classify(template.format(agent,event,ident),agent)
                assert out['review'].startswith('self-attributed') and out['route']==ROUTES[agent]
        assert classify(template.format('Codex','RESULT','E470-C1'),'Claude Duet')['review'].startswith('manual')
        assert classify(template.format('Dot','ACK','E470-R1'),'Posca')['review'].startswith('manual')
        assert classify(template.format('Thing 2','RESULT (first scheduled return)','E470-T2'),'Thing 2')['reported_event']=='RESULT'
        assert classify(template.format('Thing 2','RESULTISH (scheduled)','E470-T2'),'Thing 2')['review'].startswith('manual')
        print(len(IDS)*len(EVENTS),'role-event routes and both false-attribution controls passed')
    else:run()
