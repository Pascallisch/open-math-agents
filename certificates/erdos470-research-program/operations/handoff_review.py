"""Index new external returns that still need a personal director reply or review.

Assignment already passes to the next owner on filing under the public cards.
The existing passive monitor only reads reports and writes this local index.
"""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROLE_IDS = {'Posca': 'posca', 'Claude Duet': 'duet', 'Dot': 'dot', 'Thing 2': 'thing2'}

def refresh(state, evidence, dest):
    issued = json.loads(evidence.read_text())
    covered = {(row['agent'], row['source_commit']) for row in issued['handoffs']}
    by_return = {}
    for key, event in state.get('events', {}).items():
        if event.get('kind') not in ('role-branch return', 'commit comment'):
            continue
        if event.get('review') in ('director delivery', 'director transport control'):
            continue
        owner = event.get('owner') or event.get('reported_agent')
        if owner not in ROLE_IDS:
            continue
        source = event['url']
        role = ROLE_IDS[owner]
        if any(agent == role and sha in source for agent, sha in covered):
            continue
        timestamp = event.get('github_utc') or event.get('first_seen')
        if not timestamp or datetime.fromisoformat(timestamp.replace('Z', '+00:00')) < datetime.fromisoformat(issued['effective_at']):
            continue
        # A partial checkpoint may complete an assignment even when labelled ACK.
        # Unstructured reports await personal attribution and scope review.
        if event.get('kind') == 'commit comment' and not event.get('reported_agent'):
            continue
        excerpt = event.get('excerpt', '')
        tag = re.search(r'(?im)^\s*(?:[-*]\s*)?Return-ID:\s*([A-Za-z0-9_.-]{4,100})\s*$', excerpt)
        fingerprint = event.get('return_digest') or hashlib.sha256(excerpt.strip().encode()).hexdigest()
        group = (role, tag.group(1) if tag else fingerprint)
        row = by_return.setdefault(group, {'agent': role, 'event': event.get('reported_event') or 'triage',
                                         'sources': [], 'review': 'check completed items, authorship, claimed next assignment and actual start'})
        row['sources'].append(source)
    output = {'checked_at':datetime.now(timezone.utc).isoformat(), 'acknowledged_sources':len(covered),
              'due_for_review':list(by_return.values())}
    temp = dest.with_suffix('.tmp')
    temp.write_text(json.dumps(output, indent=2)+'\n')
    temp.replace(dest)
    return len(by_return)

def run(state):
    evidence=HERE.parent/'actual-excess-directive/evidence/return-handoffs.json'
    return refresh(state, evidence, HERE/'handoff-status.json')

if __name__ == '__main__':
    print(run(json.loads((HERE/'mailbox-state.json').read_text())))
