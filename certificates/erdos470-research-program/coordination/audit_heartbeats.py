"""Match each scheduled heartbeat to its attempt and official lead reply in the offsite journal."""

from collections import defaultdict
from datetime import datetime, timedelta, timezone
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
PRIVATE = HERE/'../../../rejoin-20261202T1721'
REF = 'refs/notes/erdos470-heartbeat-audit'
ANCHOR = '5f2ed5d1d3a91ca558de1bf338eb68e5f22e4d7f'
START = datetime.fromisoformat('2026-12-04T02:56:42+00:00')


class ArchivePending(Exception):
    """A new copy or a trailing due receipt has yet to finish reaching the archive."""


def inspect_rows(rows, start, now):
    events = defaultdict(lambda: defaultdict(list))
    for row in rows:
        kind = row.get('event')
        if kind not in {'scheduled','attempt','response','no-response','interrupted-before-state-save'}:
            continue
        due = datetime.fromisoformat(row['due'])
        if due >= start:
            events[due][kind].append(row)
    dues = sorted(events)
    completed = []
    for index, due in enumerate(dues):
        group = events[due]
        if 'no-response' in group or 'interrupted-before-state-save' in group:
            raise ValueError('Unconfirmed heartbeat event at '+due.isoformat())
        if any(len(entries) != 1 for entries in group.values()):
            raise ValueError('Repeated heartbeat journal event at '+due.isoformat())
        if 'response' not in group:
            if index != len(dues)-1:
                raise ValueError('Missing interior response at '+due.isoformat())
            if due <= now:
                raise ArchivePending('Offsite confirmation outstanding for '+due.isoformat())
            if set(group) != {'scheduled'}:
                raise ValueError('Incomplete future scheduling record at '+due.isoformat())
            continue
        if set(group) != {'scheduled','attempt','response'}:
            raise ValueError('Incomplete heartbeat record at '+due.isoformat())
        reply = group['response'][0]
        attempt = datetime.fromisoformat(group['attempt'][0]['recorded_at'])
        received = datetime.fromisoformat(reply['at'])
        if reply['http'] != 200 or reply['role'] != 'lead' or reply['degraded'] or reply.get('desk_stop'):
            raise ValueError('Desk did not confirm the lead at '+due.isoformat())
        if not 0 <= (attempt-due).total_seconds() < 10 or received < attempt:
            raise ValueError('Heartbeat timing outside the verified window at '+due.isoformat())
        completed.append((due,reply['at']))
    if not completed:
        raise ArchivePending('No complete heartbeat in the requested offsite window')
    for left,right in zip(dues,dues[1:]):
        if not 419 <= (right-left).total_seconds() <= 440:
            raise ValueError('Missing scheduled interval after '+left.isoformat())
    if dues[-1] == completed[-1][0]:
        raise ArchivePending('Next scheduling record is still outstanding in the offsite copy')
    return {'scheduled_attempts_with_confirmed_lead':len(completed),
            'first':completed[0][1], 'last':completed[-1][1], 'next_due':dues[-1].isoformat()}


def github(query, fields):
    command=['gh','api','graphql','-f','query='+query]
    for key,value in fields.items():
        command.extend(['-f',key+'='+value])
    result=subprocess.run(command,capture_output=True,text=True,timeout=12)
    if result.returncode:
        raise ArchivePending('GitHub has not yet returned the redacted archive')
    return json.loads(result.stdout)['data']['repository']


def latest(remote_only):
    if remote_only:
        first=github('query($ref:String!){repository(owner:"Pascallisch",name:"open-math-agents")'
                     '{ref(qualifiedName:$ref){target{oid}}}}',{'ref':REF})
        expected=first['ref']['target']['oid']
        state=None
    else:
        state=json.loads((PRIVATE/'heartbeat-archive-status.json').read_text())
        if state.get('error'):
            raise ArchivePending('The archive worker is retrying its last upload')
        expected=state.get('confirmed')
        if not expected or expected != state['commit']:
            raise ArchivePending('The archive worker is publishing its next journal copy')
    expression=expected+':'+ANCHOR[:2]+'/'+ANCHOR[2:]
    query=('query($ref:String!,$blob:String!){repository(owner:"Pascallisch",name:"open-math-agents")'
           '{ref(qualifiedName:$ref){target{oid}} object(expression:$blob){... on Blob{oid text}}}}')
    repo=github(query,{'ref':REF,'blob':expression})
    if repo['ref']['target']['oid'] != expected:
        raise ArchivePending('The remote journal advanced while the verifier was reading it')
    blob=repo['object']
    digest=sha256(blob['text'].encode()).hexdigest()
    rows=[json.loads(line) for line in blob['text'].splitlines()]
    if not rows or rows[0].get('target') != 'Erdos470.erdos_470.parts.i':
        raise ValueError('The expected exact target is missing from the archive')
    if state and (blob['oid'] != state['blob'] or digest != state['digest'] or len(rows) != state['rows']):
        raise ValueError('Remote journal contents do not match the offsite receipt')
    now=datetime.now(timezone.utc)
    audit=inspect_rows(rows,START,now)
    return {'checked_at':now.isoformat(),'commit':expected,'sha256':digest,
            'rows':len(rows),**audit}


def check_controls():
    first=START+timedelta(minutes=7)
    second=first+timedelta(minutes=7)
    third=second+timedelta(minutes=7)
    now=second+timedelta(seconds=20)
    def beat(d):
        s=d.isoformat()
        return [{'due':s,'event':'scheduled'},
                {'due':s,'event':'attempt','recorded_at':s},
                {'due':s,'event':'response','at':s,'http':200,'role':'lead','degraded':False}]
    rows=beat(first)+beat(second)+beat(third)[:1]
    assert inspect_rows(rows,START,now)['scheduled_attempts_with_confirmed_lead']==2
    checks=[(rows[:2]+rows[3:],ValueError), (rows+[rows[1]],ValueError),
            (rows[:-1],ArchivePending), (rows[:4],ArchivePending),
            (rows[:1]+[dict(rows[1],event='no-response')]+rows[2:],ValueError),
            (rows[:2]+[dict(rows[2],degraded=True)]+rows[3:],ValueError),
            (rows[:2]+[dict(rows[2],desk_stop=True)]+rows[3:],ValueError),
            (rows[:3]+rows[6:],ValueError)]
    for sample,kind in checks:
        try: inspect_rows(sample,START,now)
        except kind:continue
        raise AssertionError('Control should have detected a missing or unconfirmed heartbeat')
    print('One clean archive and eight missing, repeated, pending or degraded controls passed.')


def main():
    if sys.argv[1:]==['--check-audit']:
        check_controls()
        return
    remote_only=sys.argv[1:]==['--remote']
    if sys.argv[1:] and not remote_only:
        raise SystemExit('Use no arguments for a local receipt comparison, --remote for a read-only remote audit or --check-audit for controls.')
    deadline=time.monotonic()+32
    while True:
        try:
            receipt=latest(remote_only)
            break
        except (ArchivePending,subprocess.TimeoutExpired) as exc:
            if time.monotonic()>=deadline:
                raise SystemExit('Archive verification pending. '+str(exc)[:170]+'. Inspect the current lead guard.')
            time.sleep(2)
    if not remote_only:
        stamp=datetime.fromisoformat(receipt['checked_at'])
        out=HERE.parent/'priority'/('heartbeat-roundtrip-'+stamp.strftime('%Y%m%dT%H%M%S')+'.json')
        out.write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps(receipt))


if __name__=='__main__':
    main()
